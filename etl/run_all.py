# -*- coding: utf-8 -*-
"""ETL principal: CSV crudos -> dataset público + diccionario + QA."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from . import __version__, config, dictionary, mappings, salary, utils
from .fx import load_fx, wave_periods

VERSION = __version__

BASE_LABORAL = ("trabaja", "trabajo_reciente")


def _base_laboral(rows: list[dict]) -> list[dict]:
    """Personas que trabajan o trabajaron en los últimos 6 meses."""
    return [r for r in rows if r["situacion_laboral"] in BASE_LABORAL]


def _g(row: list[str], col: dict, name: str) -> str:
    return utils.get(row, col.get(name))


def _situacion_laboral(wave: str, row: list[str], col: dict) -> str:
    if wave == "2022a":
        s = utils.norm(_g(row, col, "modalidad"))
        if "sin empleo" in s:
            return "no_trabaja"
        return "trabaja" if s else "no_sabe"
    if wave == "2022b":
        estado = _g(row, col, "estado_respuesta")
        if estado == "Completed":
            return "trabaja"
        señales = (
            any(utils.get(row, i).strip() == "1" for i in col["modalidad_dummies"])
            or bool(_g(row, col, "salario_hora"))
            or any(utils.get(row, i).strip() for i in col["areas_dummies"])
            or bool(_g(row, col, "rol"))
        )
        return "trabaja" if señales else "no_sabe"
    if wave == "2023":
        s = utils.norm(_g(row, col, "modalidad")) + " " + utils.norm(_g(row, col, "presencialidad"))
        if "desemplead" in s:
            return "no_trabaja"
        return "trabaja" if s.strip() else "no_sabe"
    if wave == "2024":
        v = utils.yes_no(_g(row, col, "trabaja_industria"))
        if v is True:
            return "trabaja"
        if v is False:
            return "no_trabaja"
        return "no_sabe"
    if wave == "2025":
        s = utils.norm(_g(row, col, "trabaja_industria"))
        if s.startswith("si"):
            return "trabaja"
        if s.startswith("no, pero"):
            return "trabajo_reciente"
        if s == "no":
            return "no_trabaja"
        return "no_sabe"
    return "no_sabe"


def _violencia(wave: str, row: list[str], col: dict) -> tuple[bool | None, int | None, list[str]]:
    if wave == "2022a":
        text = _g(row, col, "violencia")
        if not text:
            return None, None, []
        s = utils.norm(text)
        motives = mappings.detect_violencia(text)
        if not motives and ("no sufri" in s or "no presencie" in s):
            return False, 0, []
        return bool(motives), len(motives), motives
    if wave == "2022b":
        motives = [
            label for idx, label in config.VIOLENCIA_2022B.items()
            if utils.get(row, idx).strip() == "1"
        ]
        no_sufri = utils.get(row, col["violencia_general"]).strip() == "1"
        if motives:
            return True, len(motives), motives
        if no_sufri:
            return False, 0, []
        return None, None, []
    if wave in {"2023", "2024"}:
        text = _g(row, col, "violencia")
        if not text:
            return None, None, []
        s = utils.norm(text)
        if "no sufri" in s or "no presencie" in s or "ninguna situacion" in s:
            return False, 0, []
        if "ns/nc" in s or "no lo se" in s:
            return None, None, []
        motives = mappings.detect_violencia(text)
        if motives:
            return True, len(motives), motives
        if "si" in s:
            return True, 1, ["otro"]
        return False, 0, []
    if wave == "2025":
        general = utils.yes_no(_g(row, col, "violencia_general"))
        dummies = [
            label for idx, label in config.VIOLENCIA_2025.items()
            if utils.norm(utils.get(row, idx)) == "si"
        ]
        if dummies:
            return True, len(dummies), dummies
        if general is True:
            return True, 1, ["general"]
        if general is False:
            return False, 0, []
        return None, None, []
    return None, None, []


def _beneficios(wave: str, row: list[str], col: dict) -> tuple[bool | None, int | None, list[str]]:
    if wave == "2022a":
        v = utils.yes_no(_g(row, col, "tiene_beneficios"))
        return v, None, []
    if wave == "2022b":
        text = _g(row, col, "beneficios_texto")
        if not text:
            return None, None, []
        lst = mappings.map_beneficios_texto(text)
        return bool(lst), len(lst), lst
    if wave in {"2023", "2024"}:
        text = _g(row, col, "beneficios_texto")
        if not text:
            return None, None, []
        lst = mappings.map_beneficios_texto(text)
        return bool(lst), len(lst), lst
    if wave == "2025":
        respondidas = any(
            not utils.is_blank(utils.get(row, idx)) for idx in config.BENEFICIOS_2025
        )
        if not respondidas:
            return None, None, []
        lst = [
            label for idx, label in config.BENEFICIOS_2025.items()
            if utils.norm(utils.get(row, idx)) == "si"
        ]
        return bool(lst), len(lst), lst
    return None, None, []


def _areas(wave: str, row: list[str], col: dict) -> list[str]:
    if wave == "2022b":
        return [
            label for idx, label in config.AREAS_2022B.items()
            if utils.get(row, idx).strip() == "1"
        ]
    if wave in {"2023", "2024", "2025"}:
        return mappings.detect_areas(_g(row, col, "areas_todas"))
    return []


def normalize_row(wave: str, idx: int, row: list[str], fx_wave: dict) -> tuple[dict, list[dict]]:
    col = config.COL[wave]
    out: dict = {c: "" for c in config.OUTPUT_COLUMNS}
    out["resp_id"] = f"{wave}-{idx:04d}"
    out["ola"] = wave
    out["calidad_ola"] = config.CALIDAD_OLA[wave]
    out["respuesta_completa"] = (
        _g(row, col, "estado_respuesta") == "Completed" if wave == "2022b" else True
    )

    situacion = _situacion_laboral(wave, row, col)
    out["situacion_laboral"] = situacion
    out["trabaja_industria"] = (
        True if situacion in {"trabaja", "trabajo_reciente"}
        else False if situacion == "no_trabaja"
        else None
    )

    # Perfil
    edad = utils.parse_age(_g(row, col, "edad")) if "edad" in col else None
    out["edad"] = edad
    out["grupo_etario"] = utils.grupo_etario(edad)

    raw_genero = _g(row, col, "genero") if "genero" in col else ""
    out["genero"] = mappings.curate_genero(wave, raw_genero)
    out["genero_h"] = mappings.map_genero(wave, raw_genero)

    out["provincia_h"] = "" if wave == "2022b" else mappings.map_provincia(_g(row, col, "provincia"))

    if wave == "2022b":
        out["nivel_educativo_h"] = ""
        out["estado_educativo_h"] = ""
    else:
        nivel, estado = mappings.map_educacion(_g(row, col, "nivel_educativo"))
        if wave in {"2022a", "2024"}:
            estado = mappings.map_estado(_g(row, col, "estado_educativo")) or estado
        out["nivel_educativo_h"] = nivel
        out["estado_educativo_h"] = estado

    if wave in {"2023", "2024"}:
        out["estado_formacion_vj_h"] = mappings.map_estado_formacion_vj(
            wave, _g(row, col, "estado_formacion_vj")
        )
    elif wave == "2025":
        out["estado_formacion_vj_h"] = mappings.map_estado_formacion_vj(
            wave, _g(row, col, "finalizo_grado")
        )
    out["tipo_institucion_formacion_h"] = (
        mappings.map_tipo_institucion_formacion(_g(row, col, "tipo_institucion_formacion"))
        if "tipo_institucion_formacion" in col else ""
    )

    out["personas_a_cargo"] = (
        mappings.map_personas_a_cargo(_g(row, col, "personas_a_cargo"))
        if "personas_a_cargo" in col else None
    )

    # Trabajo
    relacion, jornada = mappings.map_relacion_jornada(wave, row, col)
    out["relacion_trabajo_h"] = relacion
    out["jornada_h"] = jornada
    out["presencialidad_h"] = mappings.map_presencialidad(
        wave, _g(row, col, "forma_trabajo") if wave == "2022b" else _g(row, col, "presencialidad")
    )
    out["area_principal_h"] = mappings.map_area_principal(wave, _g(row, col, "area_principal"))
    out["seniority_h"] = mappings.map_seniority(wave, _g(row, col, "seniority"))
    out["liderazgo_h"] = (
        mappings.map_liderazgo(_g(row, col, "liderazgo")) if "liderazgo" in col else ""
    )
    out["liderazgo_genero_h"] = (
        mappings.map_liderazgo_genero(_g(row, col, "liderazgo_genero"))
        if "liderazgo_genero" in col else ""
    )
    out["anios_experiencia"] = utils.parse_experience(_g(row, col, "anios_experiencia"))
    out["antiguedad_industria"] = (
        utils.parse_experience(_g(row, col, "antiguedad_industria"))
        if "antiguedad_industria" in col else None
    )

    registro_key = {"2022a": "registro", "2022b": "registro", "2023": "deduccion",
                    "2024": "registro", "2025": "aportes"}[wave]
    out["situacion_registro_h"] = mappings.map_registro(wave, _g(row, col, registro_key))
    out["tipo_contrato_h"] = (
        mappings.map_tipo_contrato(_g(row, col, "tipo_contrato"))
        if "tipo_contrato" in col else ""
    )
    out["multiempleo"] = (
        mappings.map_multiempleo(_g(row, col, "cantidad_trabajos"))
        if "cantidad_trabajos" in col else None
    )
    if wave == "2025":
        out["actividad_empresa_h"] = mappings.map_actividad_empresa(_g(row, col, "actividad_empresa"))
        out["origen_empresa_h"] = mappings.map_origen_empresa(_g(row, col, "origen_empresa"))
        out["tipo_aporte_h"] = mappings.map_tipo_aporte(_g(row, col, "tipo_aporte"))
        out["aportes_jubilatorios_h"] = mappings.map_si_no_h(_g(row, col, "aportes"))
        out["horas_extras_h"] = mappings.map_si_no_h(_g(row, col, "horas_extras"))
        out["conformidad_contratacion_1_5"] = mappings.map_conformidad(
            wave, _g(row, col, "conformidad_contratacion")
        )
        out["sentido_comunidad_h"] = mappings.map_sentido_comunidad(_g(row, col, "sentido_comunidad"))

    # Salario
    out["moneda"] = "ARS" if wave == "2022a" else "" if wave == "2022b" else mappings.map_moneda(
        _g(row, col, "moneda")
    )
    sal = salary.compute_salary(wave, row, col, fx_wave, jornada, currency_hint=out["moneda"])
    for key, value in sal.items():
        out[key] = value

    # Condiciones y clima
    out["conformidad_sueldo_1_5"] = mappings.map_conformidad(
        wave, _g(row, col, "conformidad_sueldo")
    )
    out["equidad_salarial_h"] = (
        "" if wave == "2022a" else mappings.map_equidad(wave, _g(row, col, "equidad"))
    )
    if wave == "2025":
        os_ = mappings.map_obra_social(wave, _g(row, col, "obra_social"))
        pre = mappings.map_obra_social(wave, _g(row, col, "prepaga"))
        if "si" in {os_, pre}:
            out["obra_social_h"] = "si"
        elif os_ == "no" and pre == "no":
            out["obra_social_h"] = "no"
        elif "no_sabe" in {os_, pre}:
            out["obra_social_h"] = "no_sabe"
        elif "parcial" in {os_, pre}:
            out["obra_social_h"] = "parcial"
        elif os_ == "no" or pre == "no":
            out["obra_social_h"] = "no"
        else:
            out["obra_social_h"] = ""
    else:
        out["obra_social_h"] = mappings.map_obra_social(wave, _g(row, col, "obra_social"))

    out["conciliacion_dificil"] = (
        mappings.map_conciliacion(_g(row, col, "conciliacion"))
        if "conciliacion" in col else ""
    )
    out["protocolo_genero_h"] = (
        mappings.map_protocolo(_g(row, col, "protocolo"))
        if "protocolo" in col else ""
    )

    viol, viol_count, viol_motivos = _violencia(wave, row, col)
    out["violencia"] = viol
    out["violencia_count"] = viol_count

    ben, ben_count, ben_list = _beneficios(wave, row, col)
    out["tiene_beneficios"] = ben
    out["beneficios_count"] = ben_count
    out["comunidad"] = (
        mappings.map_comunidad(_g(row, col, "comunidad")) if "comunidad" in col else None
    )
    out["game_jam_h"] = (
        mappings.map_game_jam(_g(row, col, "game_jam")) if "game_jam" in col else ""
    )
    out["juegos_publicados_h"] = (
        mappings.map_juegos_publicados(_g(row, col, "juegos_publicados"))
        if "juegos_publicados" in col else ""
    )
    out["ingresos_publicacion_h"] = (
        mappings.map_ingresos_publicacion(_g(row, col, "ingresos_publicacion"))
        if "ingresos_publicacion" in col else ""
    )

    # Multiselección
    via_aprendizaje = (
        mappings.map_via_aprendizaje(_g(row, col, "via_aprendizaje"))
        if "via_aprendizaje" in col else []
    )
    acciones_genero = (
        mappings.map_acciones_genero(_g(row, col, "acciones_genero"))
        if "acciones_genero" in col else []
    )
    long_rows: list[dict] = []
    for opcion in dict.fromkeys(_areas(wave, row, col)):
        long_rows.append({"resp_id": out["resp_id"], "ola": wave, "variable": "area", "opcion": opcion})
    for opcion in dict.fromkeys(viol_motivos):
        long_rows.append({"resp_id": out["resp_id"], "ola": wave, "variable": "violencia_motivo", "opcion": opcion})
    for opcion in dict.fromkeys(ben_list):
        long_rows.append({"resp_id": out["resp_id"], "ola": wave, "variable": "beneficio", "opcion": opcion})
    for opcion in dict.fromkeys(via_aprendizaje):
        long_rows.append({"resp_id": out["resp_id"], "ola": wave, "variable": "via_aprendizaje", "opcion": opcion})
    for opcion in dict.fromkeys(acciones_genero):
        long_rows.append({"resp_id": out["resp_id"], "ola": wave, "variable": "accion_genero", "opcion": opcion})

    return out, long_rows


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: utils.csv_value(row.get(k)) for k in fieldnames})


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def quantile(values: list[float], q: float) -> float | None:
    if not values:
        return None
    s = sorted(values)
    k = (len(s) - 1) * q
    f = int(k)
    c = min(f + 1, len(s) - 1)
    if f == c:
        return s[f]
    return s[f] + (s[c] - s[f]) * (k - f)


def build_qa(wide: list[dict], files: dict[str, Path], fx: dict) -> str:
    lines = [
        "# Reporte de calidad del dataset",
        "",
        f"Versión: `{VERSION}`. Generado por `python -m etl.run_all`.",
        "",
        "## Cobertura por ola",
        "",
        "| Ola | Respuestas | Trabaja | Trabajo reciente | No trabaja | No sabe | Completas |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for wave in config.WAVES:
        rows = [r for r in wide if r["ola"] == wave]
        counts = {
            value: sum(1 for r in rows if r["situacion_laboral"] == value)
            for value in ("trabaja", "trabajo_reciente", "no_trabaja", "no_sabe")
        }
        lines.append(
            f"| {wave} | {len(rows)} | {counts['trabaja']} | "
            f"{counts['trabajo_reciente']} | "
            f"{counts['no_trabaja']} | "
            f"{counts['no_sabe']} | "
            f"{sum(1 for r in rows if r['respuesta_completa'] is True)} |"
        )

    lines += [
        "",
        "## Cobertura de salario (base de análisis)",
        "",
        "Base de análisis: `situacion_laboral` en `trabaja` o `trabajo_reciente`. "
        "Las respuestas totales incluyen a quienes no trabajan en la industria.",
        "",
        "| Ola | Respuestas | Base análisis | Con salario limpio (oficial) | % sobre base | Outliers | Sin dato | No salario | No parseable | Otra moneda |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for wave in config.WAVES:
        rows = [r for r in wide if r["ola"] == wave]
        base = _base_laboral(rows)
        clean = sum(1 for r in base if r["salary_usd_hour_clean_oficial"] not in ("", None))
        pct = 100 * clean / len(base) if base else 0
        flags = {
            f: sum(1 for r in base if r["salary_flag"] == f)
            for f in ("outlier", "missing", "no_salario", "unparseable",
                      "moneda_no_soportada", "crypto_sin_monto")
        }
        lines.append(
            f"| {wave} | {len(rows)} | {len(base)} | {clean} | {pct:.1f}% | "
            f"{flags['outlier']} | {flags['missing']} | "
            f"{flags['no_salario']} | {flags['unparseable']} | "
            f"{flags['moneda_no_soportada'] + flags['crypto_sin_monto']} |"
        )

    lines += [
        "",
        "## Resumen de salario limpio (USD/hora)",
        "",
        "| Ola | n | Mediana | P10 | P90 |",
        "|---|---:|---:|---:|---:|",
    ]
    for wave in config.WAVES:
        rows = _base_laboral([r for r in wide if r["ola"] == wave])
        of = [r["salary_usd_hour_clean_oficial"] for r in rows if r["salary_usd_hour_clean_oficial"] not in ("", None)]
        summary = [
            f"{v:.2f}" if v is not None else "—"
            for v in (quantile(of, 0.5), quantile(of, 0.1), quantile(of, 0.9))
        ]
        lines.append(f"| {wave} | {len(of)} | {summary[0]} | {summary[1]} | {summary[2]} |")

    lines += [
        "",
        "## Missingness de variables clave (base de análisis)",
        "",
        "| Variable | 2022a | 2022b | 2023 | 2024 | 2025 |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    claves = [
        "edad", "genero_h", "provincia_h", "nivel_educativo_h", "relacion_trabajo_h",
        "jornada_h", "presencialidad_h", "area_principal_h", "seniority_h",
        "anios_experiencia", "situacion_registro_h", "moneda",
        "conformidad_sueldo_1_5", "equidad_salarial_h", "obra_social_h",
    ]
    for var in claves:
        celdas = []
        for wave in config.WAVES:
            rows = _base_laboral([r for r in wide if r["ola"] == wave])
            vacios = sum(1 for r in rows if r[var] in ("", None))
            celdas.append(f"{vacios}/{len(rows)}")
        lines.append(f"| `{var}` | " + " | ".join(celdas) + " |")

    lines += [
        "",
        "## Notas de calidad",
        "",
        "- **2022b**: 434 filas, de las cuales 228 son `Completed`, 205 `Started` y 71 están vacías. "
        "Las preguntas de género, provincia, educación, seniority y moneda están codificadas sin etiquetas: "
        "se publica el código en `genero` y se dejan vacías las versiones homologadas.",
        "- **2022b**: el salario bruto mensual (col. 26) es una banda codificada 1-11, no un monto. "
        "Se usa el neto por hora (col. 25).",
        "- **2022b / 2023**: la pregunta pide sueldo por hora, pero una parte de las respuestas cargó el sueldo "
        "mensual. Esos valores quedan como `outlier` y se excluyen de `*_clean`; no se convierten por assumption.",
        "- **2024 / 2025**: cuando el texto libre no trae moneda, se usa como pista la moneda principal declarada "
        "en la ola. Si el monto sigue siendo implausible, se marca `outlier`.",
        "- **2022a**: n=54, no pregunta edad ni área cerrada. Se incluye como punto de contexto, no de tendencia.",
        "- **Salario**: todo se convierte con dólar oficial. No se imputan valores. Los outliers (fuera del rango de la ola: 0,5-200 en 2022a; "
        "0,5-100 en 2022b/2023; 0,5-300 en 2024/2025) se marcan y se excluyen de las columnas `*_clean`. "
        "La columna 60 de 2025 se conserva como referencia, pero no se usa para el cálculo.",
        "- **Denominadores**: esta tabla de cobertura, el resumen salarial y la missingness se calculan sobre la "
        "base de análisis (`situacion_laboral` en `trabaja` o `trabajo_reciente`). Las respuestas totales de 2024 y 2025 "
        "incluyen personas que no trabajan en la industria; para otros cálculos usar `trabaja_industria` o `situacion_laboral`. "
        "Los porcentajes sobre la base se ven más altos que sobre el total de respuestas (por ejemplo, 2025: 296/418 = 70.8% "
        "sobre base contra 296/501 = 59.1% sobre todas las respuestas).",
        "",
        "## Tipos de cambio usados",
        "",
        "| Ola | Período | Oficial (ARS/USD) | EUR/USD |",
        "|---|---|---:|---:|",
    ]
    for wave in config.WAVES:
        info = fx[wave]
        lines.append(
            f"| {wave} | {info['periodo_inicio']} a {info['periodo_fin']} | "
            f"{info['oficial']:.2f} | {info['eur_usd']:.4f} |"
        )
    return "\n".join(lines)


def main() -> None:
    files = utils.find_raw_files()
    fx = load_fx()
    periodos = wave_periods(files)

    wide: list[dict] = []
    long_rows: list[dict] = []
    instituciones_counter: dict[str, int] = {}
    for wave in config.WAVES:
        data = utils.read_csv(files[wave])
        rows = data[1:]
        for i, row in enumerate(rows, start=1):
            out, long = normalize_row(wave, i, row, fx[wave])
            wide.append(out)
            long_rows.extend(long)
            if wave == "2025" and out["situacion_laboral"] in {"trabaja", "trabajo_reciente"}:
                for inst in mappings.map_instituciones_formacion(
                    _g(row, config.COL[wave], "instituciones_formacion")
                ):
                    instituciones_counter[inst] = instituciones_counter.get(inst, 0) + 1

    config.DATA_DIR.mkdir(exist_ok=True)

    wide_path = config.DATA_DIR / "encuesta_wigar_wide.csv"
    long_path = config.DATA_DIR / "encuesta_wigar_multiselect.csv"
    write_csv(wide_path, config.OUTPUT_COLUMNS, wide)
    write_csv(long_path, ["resp_id", "ola", "variable", "opcion"], long_rows)

    inst_path = config.DATA_DIR / "instituciones_formacion_2025.csv"
    inst_rows = [
        {"institucion": name, "n": n}
        for name, n in sorted(instituciones_counter.items(), key=lambda x: (-x[1], x[0]))
    ]
    write_csv(inst_path, ["institucion", "n"], inst_rows)

    dict_path = config.DATA_DIR / "diccionario.csv"
    write_csv(dict_path, ["variable", "etiqueta", "grupo", "tipo", "valores", "olas", "publicable", "nota"], dictionary.dictionary_rows())

    # Schema machine-readable
    schema = {
        "name": "encuesta_wigar_wide",
        "version": VERSION,
        "description": "Encuesta a trabajadores de la industria de videojuegos de Argentina (2022-2025).",
        "fields": [
            {
                "name": row["variable"],
                "type": "boolean" if row["tipo"] == "booleano" else "number" if row["tipo"] in {"numerica", "ordinal"} else "string",
                "description": row["etiqueta"],
                "values": row["valores"],
            }
            for row in dictionary.dictionary_rows()
        ],
    }
    (config.DATA_DIR / "schema.json").write_text(json.dumps(schema, ensure_ascii=False, indent=2), encoding="utf-8")

    # Codebook legible
    (config.DOCS_DIR / "codebook.md").write_text(dictionary.codebook_md(), encoding="utf-8")

    # Data package (Frictionless)
    datapackage = {
        "name": "encuesta-wigar",
        "title": "Encuesta a Trabajadores de la Industria de Videojuegos de Argentina (2022-2025)",
        "version": VERSION,
        "licenses": [{"name": "CC-BY-4.0", "path": "https://creativecommons.org/licenses/by/4.0/"}],
        "resources": [
            {
                "name": "encuesta_wigar_wide",
                "path": "data/encuesta_wigar_wide.csv",
                "format": "csv",
                "schema": "data/schema.json",
            },
            {
                "name": "encuesta_wigar_multiselect",
                "path": "data/encuesta_wigar_multiselect.csv",
                "format": "csv",
            },
            {
                "name": "diccionario",
                "path": "data/diccionario.csv",
                "format": "csv",
            },
            {
                "name": "tipo_cambio",
                "path": "data/tipo_cambio.csv",
                "format": "csv",
            },
            {
                "name": "tipo_cambio_diario",
                "path": "data/tipo_cambio_diario.csv",
                "format": "csv",
            },
            {
                "name": "instituciones_formacion_2025",
                "path": "data/instituciones_formacion_2025.csv",
                "format": "csv",
            },
            {
                "name": "explorador",
                "path": "docs/data/explorador.json",
                "format": "json",
            },
        ],
    }
    (config.BASE / "datapackage.json").write_text(
        json.dumps(datapackage, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # QA
    qa = build_qa(wide, files, fx)
    (config.QA_DIR / "reporte_calidad.md").write_text(qa, encoding="utf-8")

    # Provenance
    output_files = [
        {"file": wide_path.name, "rows": len(wide), "sha256": sha256(wide_path)},
        {"file": long_path.name, "rows": len(long_rows), "sha256": sha256(long_path)},
        {"file": dict_path.name, "rows": len(dictionary.dictionary_rows()), "sha256": sha256(dict_path)},
        {"file": inst_path.name, "rows": len(inst_rows), "sha256": sha256(inst_path)},
        {"file": "schema.json", "sha256": sha256(config.DATA_DIR / "schema.json")},
    ]
    for fx_name, rows in (("tipo_cambio.csv", len(fx)), ("tipo_cambio_diario.csv", None)):
        fx_path = config.DATA_DIR / fx_name
        if fx_path.exists():
            item = {"file": fx_name, "sha256": sha256(fx_path)}
            if rows is not None:
                item["rows"] = rows
            output_files.append(item)

    provenance = {
        "dataset_version": VERSION,
        "data_period": {
            "inicio": min(p[0] for p in periodos.values()).isoformat(),
            "fin": max(p[1] for p in periodos.values()).isoformat(),
        },
        "source_files": [
            {
                "wave": wave,
                "file": files[wave].name,
                "sha256": sha256(files[wave]),
                "rows": len(utils.read_csv(files[wave])) - 1,
                "columns": len(utils.read_csv(files[wave])[0]),
                "periodo_inicio": periodos[wave][0].isoformat(),
                "periodo_fin": periodos[wave][1].isoformat(),
            }
            for wave in config.WAVES
        ],
        "outputs": output_files,
        "fx_sources": {
            "oficial": "https://api.argentinadatos.com/v1/cotizaciones/dolares/oficial",
            "eur_usd": "https://api.frankfurter.app/",
        },
    }
    (config.DATA_DIR / "provenance.json").write_text(json.dumps(provenance, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"OK v{VERSION}: {len(wide)} filas wide, {len(long_rows)} filas multiselect")
    for wave in config.WAVES:
        base = _base_laboral([r for r in wide if r["ola"] == wave])
        clean = sum(1 for r in base if r["salary_usd_hour_clean_oficial"] not in ("", None))
        print(f"  {wave}: base {len(base)}, salario limpio {clean} ({100*clean/len(base):.1f}%)")


if __name__ == "__main__":
    main()

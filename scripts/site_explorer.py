# -*- coding: utf-8 -*-
"""Cat?logo de variables y dataset derivado del Explorador de variables."""
from __future__ import annotations

from scripts.site_config import (
    AREA_LABELS,
    AREA_ORDER,
    CONTRACT_LABELS,
    CONTRACT_ORDER,
    GAMEJAM_LABELS,
    GAMEJAM_ORDER,
    GENDER_LABELS,
    GENDER_ORDER,
    INCOME_LABELS,
    INCOME_ORDER,
    LEADERSHIP_LABELS,
    LEADERSHIP_ORDER,
    MODALITY_LABELS,
    MODALITY_ORDER,
    PROTOCOL_LABELS,
    PROTOCOL_ORDER,
    PUBLISHED_LABELS,
    PUBLISHED_ORDER,
    SENIORITY_LABELS,
    SENIORITY_ORDER,
)

# ---------------------------------------------------------------------------
# Explorador de cruces
# ---------------------------------------------------------------------------

EXPLORADOR_YEARS = ["2023", "2024", "2025"]
EXPLORADOR_GROUPS = ["Demografía", "Trabajo", "Salario", "Condiciones", "Comunidad"]
EXPLORADOR_SALARY_ORDER = ["sin_dato", "lt5", "b5_10", "b10_20", "b20"]
EXPLORADOR_SALARY_LABELS = {
    "sin_dato": "Sin dato",
    "lt5": "Menos de USD 5",
    "b5_10": "USD 5 a <10",
    "b10_20": "USD 10 a <20",
    "b20": "USD 20 o más",
}
EXPLORADOR_SI_NO = {"true": "Sí", "false": "No"}
EXPLORADOR_VARS = [
    ("genero_h", "Género", "Demografía", GENDER_ORDER, GENDER_LABELS),
    ("grupo_etario", "Grupo etario", "Demografía",
     ["<25", "25-29", "30-34", "35-39", "40-44", "45+"], {"<25": "Menos de 25"}),
    ("provincia_h", "Provincia", "Demografía", None, {}),
    ("nivel_educativo_h", "Nivel educativo", "Demografía",
     ["secundario", "terciario", "terciario_universitario", "universitario", "posgrado"],
     {"secundario": "Secundario", "terciario": "Terciario",
      "terciario_universitario": "Terciario / universitario",
      "universitario": "Universitario", "posgrado": "Posgrado"}),
    ("estado_formacion_vj_h", "Estado de la formación de grado en videojuegos", "Demografía",
     ["completa", "en_curso", "interrumpida", "no_aplica"],
     {"completa": "Completa", "en_curso": "En curso",
      "interrumpida": "Interrumpida", "no_aplica": "No aplica"}),
    ("relacion_trabajo_h", "Relación de trabajo", "Trabajo",
     ["dependencia", "freelance", "mixto", "pasantia", "practica", "no_aplica", "otro"],
     {"dependencia": "Relación de dependencia", "freelance": "Freelance", "mixto": "Mixto",
      "pasantia": "Pasantía", "practica": "Práctica", "no_aplica": "No aplica", "otro": "Otro"}),
    ("jornada_h", "Jornada", "Trabajo", ["full_time", "part_time", "mixto"],
     {"full_time": "Full time", "part_time": "Part time", "mixto": "Mixto"}),
    ("presencialidad_h", "Presencialidad", "Trabajo", MODALITY_ORDER, MODALITY_LABELS),
    ("area_principal_h", "Área principal", "Trabajo", AREA_ORDER, AREA_LABELS),
    ("seniority_h", "Seniority", "Trabajo", SENIORITY_ORDER, SENIORITY_LABELS),
    ("situacion_registro_h", "Registro", "Trabajo",
     ["registrado", "parcial", "no_registrado", "no_sabe", "no_aplica"],
     {"registrado": "Registrado", "parcial": "Parcialmente registrado",
      "no_registrado": "No registrado", "no_sabe": "No sabe", "no_aplica": "No aplica"}),
    ("tipo_contrato_h", "Tipo de contrato", "Trabajo", CONTRACT_ORDER, CONTRACT_LABELS),
    ("multiempleo", "Multiempleo", "Trabajo", ["false", "true"],
     {"false": "Un solo trabajo", "true": "Más de un trabajo"}),
    ("salary_band", "Tramos de salario", "Salario",
     EXPLORADOR_SALARY_ORDER, EXPLORADOR_SALARY_LABELS),
    ("conformidad_sueldo_1_5", "Conformidad con el sueldo", "Salario",
     ["1", "2", "3", "4", "5"], {"1": "1 (muy disconforme)", "5": "5 (muy conforme)"}),
    ("equidad_salarial_h", "Equidad salarial", "Salario", ["si", "no", "no_sabe", "no_aplica"],
     {"si": "Sí", "no": "No", "no_sabe": "No sabe", "no_aplica": "No aplica"}),
    ("obra_social_h", "Obra social o prepaga", "Salario",
     ["si", "parcial", "no", "no_sabe", "no_aplica"],
     {"si": "Sí", "parcial": "Parcial", "no": "No", "no_sabe": "No sabe", "no_aplica": "No aplica"}),
    ("tiene_beneficios", "Beneficios laborales", "Salario", ["true", "false"], EXPLORADOR_SI_NO),
    ("violencia", "Violencia laboral", "Condiciones", ["true", "false"], EXPLORADOR_SI_NO),
    ("protocolo_genero_h", "Protocolo de género", "Condiciones", PROTOCOL_ORDER, PROTOCOL_LABELS),
    ("conciliacion_dificil", "Conciliación trabajo / vida", "Condiciones",
     ["dificil", "no_dificil"], {"dificil": "Difícil", "no_dificil": "No difícil"}),
    ("liderazgo_genero_h", "Liderazgo (quién lidera)", "Condiciones", LEADERSHIP_ORDER, LEADERSHIP_LABELS),
    ("comunidad", "Comunidad", "Comunidad", ["true", "false"], EXPLORADOR_SI_NO),
    ("game_jam_h", "Game jams", "Comunidad", GAMEJAM_ORDER, GAMEJAM_LABELS),
    ("juegos_publicados_h", "Juegos publicados", "Comunidad", PUBLISHED_ORDER, PUBLISHED_LABELS),
    ("ingresos_publicacion_h", "Ingresos por publicación", "Comunidad", INCOME_ORDER, INCOME_LABELS),
]
EXPLORADOR_DEFAULT = ("genero_h", "seniority_h")
EXPLORADOR_PRESETS = [
    ("genero_h", "seniority_h"),
    ("genero_h", "violencia"),
    ("genero_h", "estado_formacion_vj_h"),
    ("genero_h", "area_principal_h"),
    ("genero_h", "equidad_salarial_h"),
]
EXPLORADOR_VAR_KEYS = [v[0] for v in EXPLORADOR_VARS]


def explorador_value(row: dict, key: str) -> str | None:
    if key == "salary_band":
        raw = row.get("salary_usd_hour_clean_oficial") or ""
        if not raw:
            return "sin_dato"
        value = float(raw)
        if value < 5:
            return "lt5"
        if value < 10:
            return "b5_10"
        if value < 20:
            return "b10_20"
        return "b20"
    raw = row.get(key) or ""
    return raw if raw != "" else None


def build_explorador_data(wide: list[dict]) -> dict:
    rows_src = [r for r in wide if r.get("ola") in EXPLORADOR_YEARS]
    variables = []
    for key, label, group, order, labels in EXPLORADOR_VARS:
        counts: dict[str, int] = {}
        for row in rows_src:
            value = explorador_value(row, key)
            if value is not None:
                counts[value] = counts.get(value, 0) + 1
        if order is None:
            ordered = sorted(counts, key=lambda v: (-counts[v], v))
        else:
            ordered = [v for v in order if v in counts]
            ordered += sorted(v for v in counts if v not in ordered)
        variables.append({
            "key": key,
            "label": label,
            "group": group,
            "values": [[v, labels.get(v, v)] for v in ordered],
        })
    fields = ["ola", "trabaja_industria"] + EXPLORADOR_VAR_KEYS
    rows = [
        [row.get("ola", ""), row.get("trabaja_industria", "")]
        + [explorador_value(row, key) for key in EXPLORADOR_VAR_KEYS]
        for row in rows_src
    ]
    return {"years": EXPLORADOR_YEARS, "fields": fields, "variables": variables, "rows": rows}

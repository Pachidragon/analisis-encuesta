# -*- coding: utf-8 -*-
"""Homologaciones de categorías entre olas."""
from __future__ import annotations

import re

from .utils import norm

GENERO_CATEGORIAS = {
    "2022a": {
        "mujer cis", "varon cis", "no binarie", "genero fluido",
        "mujer trans", "varon trans", "otro",
    },
    "2023": {
        "mujer cis", "varon cis", "no binarie", "genero fluido",
        "mujer trans", "varon trans", "prefiero no decirlo",
    },
    "2024": {
        "hombre cis", "mujer cis", "persona no binaria/ genero queer",
        "hombre trans", "mujer trans", "genero fluido", "prefiero no decirlo",
    },
    "2025": {
        "varon", "mujer", "persona no binaria", "prefiero no contestar",
        "otra identidad/ninguna de las anteriores",
        "varon trans/masculinidad trans", "mujer trans/travesti",
    },
}


def curate_genero(wave: str, raw: str) -> str:
    """Publica solo categorías reconocidas; el texto libre se agrupa en 'otro'."""
    value = (raw or "").strip()
    if not value:
        return ""
    if wave == "2022b":
        return f"codigo_{value}"
    if norm(value) in GENERO_CATEGORIAS.get(wave, set()):
        return value
    return "otro"


def map_genero(wave: str, raw: str) -> str:
    if wave == "2022b":
        return ""
    s = norm(raw)
    if not s:
        return ""
    if "mujer trans" in s:
        return "mujer_trans"
    if "varon trans" in s or "masculinidad trans" in s:
        return "varon_trans"
    if "mujer cis" in s or s == "mujer":
        return "mujer_cis"
    if "varon cis" in s or "hombre cis" in s or "hombre normal" in s or s == "varon":
        return "varon_cis"
    if "no binarie" in s or "no binaria" in s or "no binario" in s or "genero queer" in s:
        return "no_binario"
    if "genero fluido" in s or "genero no conforme" in s:
        return "no_binario"
    if "prefiero no" in s:
        return "prefiero_no_decir"
    if "otro" in s or "otra identidad" in s or "sin genero" in s:
        return "otro"
    return "otro"


def map_provincia(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "ciudad autonoma de buenos aires" in s or "caba" in s or "capital federal" in s:
        return "CABA"
    mapa = {
        "buenos aires": "Buenos Aires",
        "cordoba": "Córdoba",
        "santa fe": "Santa Fe",
        "mendoza": "Mendoza",
        "tucuman": "Tucumán",
        "tierra del fuego": "Tierra del Fuego",
        "la pampa": "La Pampa",
        "la rioja": "La Rioja",
        "neuquen": "Neuquén",
        "san juan": "San Juan",
        "salta": "Salta",
        "entre rios": "Entre Ríos",
        "misiones": "Misiones",
        "chaco": "Chaco",
        "corrientes": "Corrientes",
        "jujuy": "Jujuy",
        "rio negro": "Río Negro",
        "chubut": "Chubut",
        "san luis": "San Luis",
        "catamarca": "Catamarca",
        "formosa": "Formosa",
        "santiago del estero": "Santiago del Estero",
        "santa cruz": "Santa Cruz",
    }
    for key, value in mapa.items():
        if key in s:
            return value
    if any(x in s for x in ["exterior", "uruguay", "chile", "brasil", "espana", "mexico", "colombia"]):
        return "Exterior"
    return raw.strip()


def map_educacion(raw: str) -> tuple[str, str]:
    """Devuelve (nivel, estado)."""
    s = norm(raw)
    if not s:
        return "", ""
    estado = ""
    if "incompleto" in s:
        estado = "incompleto"
    elif "completo" in s:
        estado = "completo"
    elif "cursando" in s:
        estado = "cursando"
    nivel = ""
    if "posgrado" in s or "posdoctorado" in s or "doctorado" in s or "maestria" in s:
        nivel = "posgrado"
    elif "universitario" in s and "terciario" in s:
        nivel = "terciario_universitario"
    elif "universitario" in s:
        nivel = "universitario"
    elif "terciario" in s:
        nivel = "terciario"
    elif "secundario" in s:
        nivel = "secundario"
    elif "primario" in s:
        nivel = "primario"
    else:
        nivel = "otro"
    return nivel, estado


def map_estado(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "incompleto" in s:
        return "incompleto"
    if "completo" in s:
        return "completo"
    if "cursando" in s or "en curso" in s:
        return "cursando"
    return ""


def map_estado_formacion_vj(wave: str, raw: str) -> str:
    """Estado de la formación de grado en videojuegos (2023-2025)."""
    s = norm(raw)
    if not s:
        return ""
    if s.startswith("no aplica"):
        return "no_aplica"
    if s in {"si", "si, la finalice", "completo", "completa", "finalizada", "finalizado"}:
        return "completa"
    if "en curso" in s or "cursando" in s:
        return "en_curso"
    if "interrump" in s or "incomplet" in s or "deje" in s:
        return "interrumpida"
    if s.startswith("no"):
        return "interrumpida"
    return ""


def map_conformidad(wave: str, raw: str) -> int | None:
    if wave == "2023":
        s = norm(raw)
        mapa = {
            "muy disconforme": 1,
            "disconforme": 2,
            "ni conforme ni disconforme": 3,
            "conforme": 4,
            "muy conforme": 5,
        }
        return mapa.get(s)
    n = to_float_local(raw)
    if n is None or n < 1 or n > 5:
        return None
    return int(round(n))


def to_float_local(value: str) -> float | None:
    from .utils import to_float
    return to_float(value)


def _modalidad_2022b(row: list[str], idxs: list[int]) -> tuple[str, str]:
    seleccion = {i for i in idxs if i < len(row) and row[i].strip() == "1"}
    if not seleccion:
        return "", ""
    dependencia = bool(seleccion & {14, 15, 16, 17})
    freelance = bool(seleccion & {18, 19})
    if dependencia and freelance:
        relacion = "mixto"
    elif dependencia:
        relacion = "dependencia"
    elif freelance:
        relacion = "freelance"
    elif 20 in seleccion:
        relacion = "pasantia"
    elif 21 in seleccion:
        relacion = "practica"
    else:
        relacion = "otro"
    full = bool(seleccion & {14, 16, 18})
    part = bool(seleccion & {15, 17, 19})
    if full and part:
        jornada = "mixto"
    elif full:
        jornada = "full_time"
    elif part:
        jornada = "part_time"
    else:
        jornada = ""
    return relacion, jornada


def _modalidad_texto(raw: str) -> tuple[str, str]:
    s = norm(raw)
    if not s:
        return "", ""
    if "desemplead" in s:
        return "no_aplica", ""
    dependencia = "relacion de dependencia" in s
    freelance = any(x in s for x in ["freelance", "monotributo", "contractor", "independiente"])
    pasantia = "pasant" in s
    practica = "practica" in s and not pasantia
    if dependencia and freelance:
        relacion = "mixto"
    elif dependencia:
        relacion = "dependencia"
    elif freelance:
        relacion = "freelance"
    elif pasantia:
        relacion = "pasantia"
    elif practica:
        relacion = "practica"
    else:
        relacion = "otro"
    full = "full time" in s or "full-time" in s or "fulltime" in s
    part = "part time" in s or "part-time" in s or "parttime" in s
    if full and part:
        jornada = "mixto"
    elif full:
        jornada = "full_time"
    elif part:
        jornada = "part_time"
    else:
        jornada = ""
    return relacion, jornada


def map_relacion_jornada(wave: str, row: list[str], col: dict) -> tuple[str, str]:
    if wave == "2022a":
        s = norm(row[col["modalidad"]])
        if not s or "sin empleo" in s:
            return "no_aplica", ""
        if "freelance" in s:
            relacion = "freelance"
        elif "pasant" in s:
            relacion = "pasantia"
        elif "practica" in s:
            relacion = "practica"
        else:
            relacion = "dependencia"
        if "full-time" in s or "full time" in s:
            jornada = "full_time"
        elif "part-time" in s or "part time" in s:
            jornada = "part_time"
        else:
            jornada = ""
        return relacion, jornada
    if wave == "2022b":
        return _modalidad_2022b(row, col["modalidad_dummies"])
    if wave in {"2023", "2024"}:
        return _modalidad_texto(row[col["modalidad"]])
    if wave == "2025":
        s = norm(row[col["relacion_trabajo"]])
        if "empleado" in s:
            relacion = "dependencia"
        elif "propia actividad" in s or "freelance" in s:
            relacion = "freelance"
        else:
            relacion = ""
        j = norm(row[col["jornada"]])
        if "full time" in j:
            jornada = "full_time"
        elif "part time" in j:
            jornada = "part_time"
        else:
            jornada = ""
        return relacion, jornada
    return "", ""


def map_presencialidad(wave: str, raw: str) -> str:
    if wave == "2022a":
        return ""
    s = norm(raw)
    if wave == "2022b":
        return {"1": "remoto", "2": "hibrido", "3": "presencial", "4": "no_aplica"}.get(s, "")
    if "remoto" in s:
        return "remoto"
    if "hibrido" in s:
        return "hibrido"
    if "presencial" in s:
        return "presencial"
    if "desemplead" in s:
        return "no_aplica"
    return ""


AREA_KEYWORDS = [
    ("desarrollo", ["desarrollo"]),
    ("arte", ["artes graficas", "arte"]),
    ("game_design", ["game design"]),
    ("management", ["management"]),
    ("sonido", ["sonido"]),
    ("qa", [r"\bqa\b"]),
    ("ensenanza", ["ensenanza"]),
    ("marketing", ["marketing", "comunicaciones"]),
    ("rrhh", ["rrhh", "legales", "contabilidad"]),
    ("esports", ["esports"]),
    ("streaming", ["streaming", "creacion de contenido"]),
    ("letras", ["letras"]),
]


def detect_areas(raw: str) -> list[str]:
    s = norm(raw)
    if not s:
        return []
    encontrados: list[tuple[int, str]] = []
    for canonical, keys in AREA_KEYWORDS:
        posiciones = [m.start() for k in keys for m in [re.search(k, s)] if m]
        if posiciones:
            encontrados.append((min(posiciones), canonical))
    encontrados.sort()
    areas = [a for _, a in encontrados]
    if not areas and "otro" in s:
        return ["otro"]
    return areas


def map_area_principal(wave: str, raw: str) -> str:
    if wave == "2022a":
        return ""
    areas = detect_areas(raw)
    return areas[0] if areas else ""


def map_seniority(wave: str, raw: str) -> str:
    if wave == "2022b":
        return ""
    s = norm(raw)
    if not s:
        return ""
    if "trainee" in s or "pasante" in s:
        return "trainee"
    if "junior" in s:
        return "junior"
    if "semi" in s:
        return "semi_senior"
    if "senior" in s:
        return "senior"
    if "lead" in s or "lider" in s or "principal" in s or "manager" in s:
        return "lead"
    if "direccion" in s or "director" in s or "ceo" in s or "coo" in s:
        return "direccion"
    if "no aplica" in s or "no poseo" in s or "no aplica" in s:
        return "no_aplica"
    return "otro"


def map_registro(wave: str, raw: str) -> str:
    if wave == "2022b":
        return {"1": "registrado", "2": "no_registrado", "3": "parcial"}.get(raw.strip(), "")
    s = norm(raw)
    if not s:
        return ""
    if "no percibo salario" in s or "no aplica" in s:
        return "no_aplica"
    if "no lo se" in s or "no se" in s or "ns/nc" in s:
        return "no_sabe"
    if "parcial" in s or "parte en blanco" in s or "solo una parte" in s:
        return "parcial"
    if "todo en negro" in s or s.startswith("no"):
        return "no_registrado"
    if "todo en blanco" in s or s.startswith("si") or "registrado" in s:
        return "registrado"
    return ""


def map_moneda(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "mixto" in s:
        return "Mixto"
    if "cripto" in s:
        return "Cripto"
    if "no cobro" in s or "no percibo" in s:
        return "No cobra"
    if "dolar canadiense" in s:
        return "CAD"
    if "dolar" in s or "usd" in s or "estadounidense" in s:
        return "USD"
    if "euro" in s or "eur" in s:
        return "EUR"
    if "peso" in s or "ars" in s:
        return "ARS"
    return ""


def map_equidad(wave: str, raw: str) -> str:
    if wave == "2022b":
        return {"1": "si", "2": "no_sabe", "3": "no"}.get(raw.strip(), "")
    s = norm(raw)
    if not s:
        return ""
    if "no paga" in s:
        return "no"
    if "paga sueldos equitativos" in s or s.startswith("si, paga") or s.startswith("si paga"):
        return "si"
    if "no aplica" in s:
        return "no_aplica"
    if "ns/nc" in s or "no lo se" in s or "no se" in s or "desconozco" in s or "no tengo idea" in s:
        return "no_sabe"
    return "no_sabe"


def map_obra_social(wave: str, raw: str) -> str:
    if wave == "2022b":
        return {
            "1": "si",
            "2": "no",
            "3": "parcial",
            "4": "no_sabe",
            "5": "no_aplica",
        }.get(raw.strip(), "")
    s = norm(raw)
    if not s:
        return ""
    if "no aplica" in s or "pasantia" in s:
        return "no_aplica"
    if "no lo se" in s or "no se" in s:
        return "no_sabe"
    if "parcial" in s or "parte" in s or "solo una parte" in s:
        return "parcial"
    if s.startswith("si") or "me pagan" in s or "pagan mi" in s:
        return "si"
    if s.startswith("no") or "pago mi" in s or "pago por mi" in s or "sin obra" in s or "no tengo" in s:
        return "no"
    return ""


def map_personas_a_cargo(raw: str) -> bool | None:
    s = norm(raw)
    if s in {"si", "sí"}:
        return True
    if s == "no":
        return False
    return None


def map_beneficios_texto(raw: str) -> list[str]:
    s = norm(raw)
    if not s or "no conte con beneficios" in s or s in {"ninguno", "no", "no tengo"}:
        return []
    reglas = [
        ("vacaciones_pagas", ["vacaciones"]),
        ("dia_cumpleanos", ["cumpleanos"]),
        ("horas_extras_pagas", ["horas extras"]),
        ("bonos", ["bonos"]),
        ("capacitaciones", ["capacitacion"]),
        ("internet", ["internet"]),
        ("insumos", ["insumos", "silla", "computadora"]),
        ("software", ["software", "licencias"]),
        ("prepaga", ["prepaga"]),
        ("obra_social", ["obra social"]),
        ("descuentos", ["descuento"]),
        ("guarderia", ["guarderia"]),
        ("asignaciones_familiares", ["asignaciones"]),
        ("licencias_estudio", ["estudio", "examen"]),
        ("licencia_enfermedad_cargo", ["enfermedad de personas a cargo"]),
        ("licencia_adopcion", ["adopcion"]),
        ("licencia_maternidad_paternidad", ["maternidad", "paternidad"]),
        ("aguinaldo", ["aguinaldo"]),
        ("art", [r"\bart\b"]),
        ("feriados", ["feriados"]),
        ("enfermedad_paga", ["enfermedad"]),
    ]
    out: list[str] = []
    for canonical, keys in reglas:
        if any(re.search(k, s) for k in keys):
            out.append(canonical)
    # "enfermedad" genérica no debe sumarse si ya está la de personas a cargo.
    if "licencia_enfermedad_cargo" in out and "enfermedad_paga" in out:
        out.remove("enfermedad_paga")
    return out


def detect_violencia(raw: str) -> list[str]:
    s = norm(raw)
    if not s:
        return []
    if "no sufri" in s or "no presencie" in s or "ninguna situacion" in s:
        return []
    if "ns/nc" in s or "no lo se" in s:
        return []
    out: list[str] = []
    if "genero o expresion de genero" in s:
        out.append("genero")
    else:
        if "expresion de genero" in s:
            out.append("expresion_genero")
        if "genero" in s:
            out.append("genero")
    reglas = [
        ("diferencia_jerarquia", ["diferencia de jerarquia", "diferencias de jerarquia"]),
        ("discapacidad", ["discapacidad"]),
        ("etnia", ["etnia"]),
        ("orientacion_sexual", ["orientacion sexual"]),
        ("otro", ["otro"]),
    ]
    for canonical, keys in reglas:
        if any(k in s for k in keys):
            out.append(canonical)
    # Conservar orden y únicos.
    vistos: set[str] = set()
    return [x for x in out if not (x in vistos or vistos.add(x))]


def map_liderazgo(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "no, no tengo" in s or "no tengo personas" in s:
        return "no"
    if "manager" in s or "director" in s:
        return "manager"
    if "ceo" in s or "cco" in s or "cto" in s:
        return "direccion"
    if "lider" in s or "coordinador" in s:
        return "lider"
    if "si" in s:
        return "lider"
    return ""


def map_liderazgo_genero(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "no aplica" in s:
        return "no_aplica"
    if "ns/nc" in s or "no lo se" in s:
        return "no_sabe"
    if "balanceado" in s:
        return "balanceado"
    if "varones" in s or "hombre cis" in s or "varon cis" in s:
        return "varones"
    if "mujeres" in s or "mujer cis" in s or "mujer trans" in s:
        return "mujeres"
    if "lgbtiq" in s or "otras identidades" in s or "genero fluido" in s or "genero no conforme" in s or "persona no binaria" in s:
        return "otras"
    return ""


def map_protocolo(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "ns/nc" in s or "no lo se" in s:
        return "no_sabe"
    if s.startswith("si"):
        return "si"
    if s.startswith("no"):
        return "no"
    return ""


def map_conciliacion(raw: str) -> str:
    s = norm(raw)
    if s.startswith("si"):
        return "dificil"
    if s.startswith("no"):
        return "no_dificil"
    return ""


def map_multiempleo(raw: str) -> bool | None:
    s = norm(raw)
    if "mas de un trabajo" in s or "más de un trabajo" in s:
        return True
    if "un trabajo" in s:
        return False
    return None


def map_tipo_contrato(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "no firme" in s:
        return "sin_contrato"
    if "indeterminado" in s:
        return "indeterminado"
    if "proyecto particular" in s:
        return "proyecto"
    if "tiempo determinado" in s or "plazo fijo" in s:
        return "plazo_fijo"
    return ""


def map_comunidad(raw: str) -> bool | None:
    s = norm(raw)
    if s.startswith("si"):
        return True
    if s.startswith("no"):
        return False
    return None


def map_game_jam(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "no participe" in s:
        return "no"
    if "1 o 2" in s:
        return "1_2"
    if "3 a 5" in s:
        return "3_5"
    if "6 o mas" in s:
        return "6_mas"
    return ""


def map_juegos_publicados(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "ambos" in s:
        return "ambos"
    if "independiente" in s:
        return "independiente"
    if "relacion de dependencia" in s:
        return "dependencia"
    if s.startswith("no"):
        return "no"
    return ""


def map_ingresos_publicacion(raw: str) -> str:
    s = norm(raw)
    if not s:
        return ""
    if "no participe" in s:
        return "no_participo"
    if "no obtuve" in s:
        return "no_ingresos"
    if "esporadico" in s:
        return "esporadicos"
    if "regular" in s:
        return "regulares"
    return ""


def map_via_aprendizaje(raw: str) -> list[str]:
    """Vías de aprendizaje 2025 (selección múltiple)."""
    s = norm(raw)
    if not s:
        return []
    out: list[str] = []
    if "carrera de grado" in s:
        if "no enfocada en videojuegos" in s:
            out.append("carrera_no_vj")
        if re.search(r"(?<!no )enfocada en videojuegos", s):
            out.append("carrera_vj")
    if "hice cursos" in s:
        out.append("cursos")
    if "talleres o cursos cortos" in s:
        out.append("talleres")
    if "autodidacta" in s:
        out.append("autodidacta")
    if "experiencias colaborativas" in s:
        out.append("experiencias")
    if "capacitaciones en el trabajo" in s:
        out.append("capacitaciones")
    return out


def map_tipo_institucion_formacion(raw: str) -> str:
    """Tipo de institución de formación 2025: pública, privada, mixta o no aplica."""
    s = norm(raw)
    if not s:
        return ""
    if "no aplica" in s:
        return "no_aplica"
    publica = "publica" in s
    privada = "privada" in s
    if publica and privada:
        return "mixta"
    if publica:
        return "publica"
    if privada:
        return "privada"
    return ""


_INSTITUCION_ALIASES = {
    norm("Universidad nacional del litoral (UNL)"): "Univ. Nacional del Litoral (UNL)",
    norm("Universidad Nacional de Cordoba (UNC)"): "Universidad Nacional de Córdoba (UNC)",
}


def map_instituciones_formacion(raw: str) -> list[str]:
    """Instituciones 2025 (selección múltiple) canonicalizadas para agregación."""
    text = (raw or "").strip()
    if not text or "no aplica" in norm(text) and "," not in text:
        return []
    # El nombre de UPATecO trae una coma interna; se protege antes de separar opciones.
    protected = text.replace(
        "Universidad Provincial de Administración, Tecnología y Oficios (UPATecO)",
        "Universidad Provincial de Administración\u0001 Tecnología y Oficios (UPATecO)",
    )
    out: list[str] = []
    for part in protected.split(","):
        name = part.replace("\u0001", ",").strip()
        if not name or name.lower().startswith("no aplica"):
            continue
        name = _INSTITUCION_ALIASES.get(norm(name), name)
        if name not in out:
            out.append(name)
    return out


def map_actividad_empresa(raw: str) -> str:
    s = norm(raw)
    mapa = {
        "estudio de videojuegos": "estudio_videojuegos",
        "software y servicios informaticos": "software_servicios_informaticos",
        "educacion": "educacion",
        "audiovisual": "audiovisual",
        "marketing y publicidad": "marketing_publicidad",
        "otros": "otros",
        "esports": "esports",
        "medios de comunicacion": "medios_comunicacion",
        "localizacion": "localizacion",
    }
    return mapa.get(s, "")


def map_origen_empresa(raw: str) -> str:
    s = norm(raw)
    if "organismo publico" in s or s == "publico":
        return "publico"
    if "nacional" in s:
        return "nacional"
    if "extranjer" in s:
        return "extranjero"
    if "mixt" in s:
        return "mixto"
    return ""


def map_tipo_aporte(raw: str) -> str:
    s = norm(raw)
    if "monotributo" in s:
        return "monotributo"
    if "autonomo" in s:
        return "autonomo"
    if "caja provincial" in s:
        return "caja_provincial"
    if "no pago ninguna" in s or "ninguna" in s:
        return "ninguna"
    return ""


def map_si_no_h(raw: str) -> str:
    s = norm(raw)
    if s.startswith("si"):
        return "si"
    if s.startswith("no"):
        return "no"
    return ""


def map_acciones_genero(raw: str) -> list[str]:
    s = norm(raw)
    if not s:
        return []
    mapping = [
        ("ninguna", "no se realizaron ninguna de estas acciones"),
        ("cursos_capacitacion", "cursos y charlas de capacitacion sobre genero y diversidad"),
        ("inclusion_personajes", "inclusion de personajes de genero diverso en los videojuegos"),
        ("protocolos_etica", "implementacion de protocolos y normativas de conducta etica interna"),
        ("perspectiva_genero_tematica", "inclusion de la perspectiva de genero y la diversidad en la tematica de los videojuegos"),
        ("eventos_reconocimiento", "eventos de reconocimiento de logros y trayectorias de mujeres"),
        ("recursos_transicion", "recursos y apoyo para procesos de transicion"),
    ]
    out: list[str] = []
    for code, needle in mapping:
        if needle in s:
            out.append(code)
    return out


def map_sentido_comunidad(raw: str) -> str:
    """Categoriza la respuesta breve abierta sobre 'comunidad' en ejes temáticos."""
    s = norm(raw)
    if not s:
        return ""
    if s in {"ns/nc", "nsnc", "no se", "no sabe", "no tengo", "ni idea"} or s.startswith("ns/"):
        return "ns_nc"
    neg = [
        "hipocresia", "humo", "ilusorio", "desarmada", "segregada", "competencia",
        "desconocida", "procastinacion", "subsidio", "lobby", "ermitanio", "rara vez",
        "todo lo que esta bien",
    ]
    if s == "progre" or any(k in s for k in neg):
        return "critica"
    apoyo = [
        "apoyo", "ayuda", "soporte", "contencion", "acompanamiento", "cuidado",
        "comprension", "solidar", "fortaleza", "fuerza", "guia", "esperanza", "amor",
    ]
    if any(k in s for k in apoyo):
        return "apoyo"
    colab = [
        "colaboracion", "cooperacion", "compartir", "intercambio", "construccion colectiva",
        "contribucion", "trabajo en equipo", "voluntad", "compromiso", "socialiaza",
        "ayudarse", "apoyarse", "asistir", "asisten", "darse a conocer",
    ]
    if any(k in s for k in colab):
        return "colaboracion"
    aprend = [
        "oportunidad", "progreso", "crecimiento", "aprendizaje", "aprende", "informacion",
        "conocimiento", "formacion", "avance", "impulso", "cultura", "experiencia",
        "posibilidad", "laboral", "proyectos", "desarrollo", "hacer", "referencia",
        "difusion", "voz", "validacion", "identidad",
    ]
    if any(k in s for k in aprend):
        return "aprendizaje"
    redes = [
        "contacto", "networking", "conexion", "interconexion", "vinculo", "lazo",
        "comunicacion", "encuentro", "discord", "whatsapp", "telegram", "gamejam",
        "evento", "charla", " red", "gremio", "sindicato", "organizacion",
        "institucionalidad", "canales", "streamers", "espacios de trabajo",
        "grupos de interes", "grupos de devs", "grupos de lobby", "intercambio de ideas",
    ]
    if any(k in s for k in redes) or s.startswith("red") or s in {"red", "redes"}:
        return "redes"
    pert = [
        "companerismo", "camaraderia", "fraternidad", "amistad", "union", "unidad",
        "grupo", "agrupacion", "colectivo", "conjunto", "equipo", "gente", "personas",
        "comunidad", "tribu", "familia", "hogar", "casa", "pertenencia", "inclusion",
        "espacio", "lugar", "sociedad", "nerds", "especialistas", "fans", "colegas",
        "integracion", "horizontalidad", "respeto", "ecosistema", "entusiasmo",
        "escencial", "copada", "piolisima", "grande", "indie",
    ]
    if any(k in s for k in pert):
        return "pertenencia"
    if "trabajo" in s:
        return "aprendizaje"
    return "otro"

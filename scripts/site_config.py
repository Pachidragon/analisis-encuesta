# -*- coding: utf-8 -*-
"""Constantes, URLs y etiquetas del sitio."""
from __future__ import annotations

from etl import __version__

VERSION = __version__
REPO_URL = "https://github.com/Pachidragon/analisis-encuesta"
SITE_URL = "https://pachidragon.github.io/analisis-encuesta/"

# Maqueta en desarrollo: muestra un cartel en todas las páginas y pide a los
# buscadores que no indexen el sitio. Poner en False al publicar la versión final.
SITE_IN_DEVELOPMENT = True

YEARS_TOPIC = ["2023", "2024", "2025"]
YEARS_CALIDAD = ["2022b", "2023", "2024", "2025"]
YEARS_SERIES = ["2022b", "2023", "2024", "2025"]
YEARS_SERIES_PARIDAD = ["2023", "2024", "2025"]
YEARS_COMUNIDAD = ["2025"]
DEFAULT_YEAR = "2025"
TOPIC_IDS = ["salarios", "paridad", "condiciones", "roles", "comunidad", "caracterizacion", "formacion"]

INFORMES_URL = "https://sites.google.com/view/trabajadoresenvjargentina/informes"
PODCAST_PLAYLIST = "https://www.youtube.com/playlist?list=PLZRDdqcYhNg0"
PODCAST_EPISODES = [
    {
        "id": "G6Y8jIIt_zg",
        "number": "001",
        "text": "t183",
        "title": "Videojuegos, producción y ocio",
        "url": "https://www.youtube.com/watch?v=G6Y8jIIt_zg&list=PLZRDdqcYhNg0&index=11",
    },
    {
        "id": "wXZYPgm792U",
        "number": "002",
        "text": "t184",
        "title": "Industrias culturales: manija hay, faltan puertas",
        "url": "https://www.youtube.com/watch?v=wXZYPgm792U&list=PLZRDdqcYhNg0&index=8",
    },
    {
        "id": "j-EeQKg3vzk",
        "number": "003",
        "text": "t185",
        "title": "Formación de profesionales y exportación de talento",
        "url": "https://www.youtube.com/watch?v=j-EeQKg3vzk&list=PLZRDdqcYhNg0&index=4",
    },
]

SENIORITY_ORDER = ["trainee", "junior", "semi_senior", "senior", "lead", "direccion", "no_aplica", "otro"]
SENIORITY_LABELS = {
    "trainee": "Trainee", "junior": "Junior", "semi_senior": "Semi Senior",
    "senior": "Senior", "lead": "Lead", "direccion": "Dirección",
    "no_aplica": "No aplica", "otro": "Otro",
}
MODALITY_ORDER = ["remoto", "hibrido", "presencial", "no_aplica"]
MODALITY_LABELS = {"remoto": "Remoto", "hibrido": "Híbrido", "presencial": "Presencial", "no_aplica": "No aplica"}
AGE_ORDER = ["<25", "25-29", "30-34", "35-39", "40-44", "45+"]
AGE_LABELS = {
    "<25": "Menos de 25", "25-29": "25-29", "30-34": "30-34",
    "35-39": "35-39", "40-44": "40-44", "45+": "45+",
}
EDUCATION_ORDER = ["secundario", "terciario", "terciario_universitario", "universitario", "posgrado"]
EDUCATION_LABELS = {
    "secundario": "Secundario", "terciario": "Terciario",
    "terciario_universitario": "Terciario / universitario",
    "universitario": "Universitario", "posgrado": "Posgrado",
}
VIA_APRENDIZAJE_LABELS = {
    "carrera_vj": "Carrera de grado en VJ",
    "carrera_no_vj": "Carrera de grado fuera de VJ",
    "cursos": "Cursos con certificado",
    "talleres": "Talleres o cursos cortos",
    "autodidacta": "Autodidacta",
    "experiencias": "Experiencias colaborativas",
    "capacitaciones": "Capacitaciones en el trabajo",
}
ESTADO_FORMACION_ORDER = ["completa", "en_curso", "interrumpida", "no_aplica"]
ESTADO_FORMACION_LABELS = {
    "completa": "Completa", "en_curso": "En curso",
    "interrumpida": "Interrumpida", "no_aplica": "No aplica",
}
TIPO_INSTITUCION_ORDER = ["publica", "privada", "mixta"]
TIPO_INSTITUCION_LABELS = {"publica": "Pública", "privada": "Privada", "mixta": "Mixta"}
GENDER_GROUP_ORDER = ["mujeres", "varones", "no_binario", "otro"]
GENDER_GROUP_LABELS = {
    "mujeres": "Mujeres", "varones": "Varones",
    "no_binario": "No binario", "otro": "Otro / no dice",
}
GENDER_GROUP_COLORS = {
    "mujeres": "#ff2d9b", "varones": "#b6ff2e",
    "no_binario": "#8b5cf6", "otro": "#a78bfa",
}
ACTIVITY_ORDER = [
    "estudio_videojuegos", "software_servicios_informaticos", "educacion", "audiovisual",
    "marketing_publicidad", "otros", "esports", "medios_comunicacion", "localizacion",
]
ACTIVITY_LABELS = {
    "estudio_videojuegos": "Estudio de videojuegos",
    "software_servicios_informaticos": "Software y servicios informáticos",
    "educacion": "Educación", "audiovisual": "Audiovisual",
    "marketing_publicidad": "Marketing y publicidad", "otros": "Otros",
    "esports": "Esports", "medios_comunicacion": "Medios de comunicación",
    "localizacion": "Localización",
}
ORIGIN_ORDER = ["nacional", "extranjero", "mixto", "publico"]
ORIGIN_LABELS = {
    "nacional": "Nacional", "extranjero": "Extranjero",
    "mixto": "Mixto", "publico": "Público",
}
APORTE_ORDER = ["monotributo", "ninguna", "autonomo", "caja_provincial"]
APORTE_LABELS = {
    "monotributo": "Monotributo", "ninguna": "No paga ninguna",
    "autonomo": "Autónomo", "caja_provincial": "Caja provincial o profesional",
}
LABOR_RIGHTS_ORDER = [
    "obra_social", "art", "enfermedad_paga", "aguinaldo", "horas_extras_pagas",
    "vacaciones_pagas", "feriados", "licencias_estudio",
    "licencia_maternidad_paternidad", "licencia_enfermedad_cargo",
    "licencia_adopcion", "asignaciones_familiares", "guarderia",
]
LABOR_RIGHTS_LABELS = {
    "obra_social": "Obra social",
    "art": "ART",
    "enfermedad_paga": "Días pagos por enfermedad",
    "aguinaldo": "Aguinaldo",
    "horas_extras_pagas": "Horas extras pagadas",
    "vacaciones_pagas": "Vacaciones pagas",
    "feriados": "Feriados o días de descanso",
    "licencias_estudio": "Días de estudio pagos",
    "licencia_maternidad_paternidad": "Licencia por maternidad / paternidad",
    "licencia_enfermedad_cargo": "Licencia por enfermedad de personas a cargo",
    "licencia_adopcion": "Licencia por adopción",
    "asignaciones_familiares": "Asignaciones familiares",
    "guarderia": "Guardería / compensación afín",
}
ACCIONES_ORDER = [
    "ninguna", "cursos_capacitacion", "inclusion_personajes", "protocolos_etica",
    "perspectiva_genero_tematica", "eventos_reconocimiento", "recursos_transicion",
]
ACCIONES_LABELS = {
    "ninguna": "Ninguna de estas acciones",
    "cursos_capacitacion": "Cursos y charlas de capacitación",
    "inclusion_personajes": "Inclusión de personajes de género diverso",
    "protocolos_etica": "Protocolos y conducta ética interna",
    "perspectiva_genero_tematica": "Perspectiva de género en la temática",
    "eventos_reconocimiento": "Eventos de reconocimiento de mujeres",
    "recursos_transicion": "Recursos y apoyo para procesos de transición",
}
SENTIDO_ORDER = [
    "pertenencia", "apoyo", "colaboracion", "redes", "aprendizaje",
    "ns_nc", "critica", "otro",
]
SENTIDO_LABELS = {
    "pertenencia": "Comunidad y pertenencia",
    "apoyo": "Apoyo y contención",
    "colaboracion": "Colaboración y cooperación",
    "redes": "Redes, contactos y encuentros",
    "aprendizaje": "Aprendizaje y oportunidades",
    "ns_nc": "Ns/Nc",
    "critica": "Crítica o distancia",
    "otro": "Otro",
}
MONEDA_ORDER = ["ARS", "USD", "Cripto", "Mixto", "No cobra", "EUR", "CAD"]
MONEDA_LABELS = {
    "ARS": "Pesos (ARS)", "USD": "Dólares (USD)", "EUR": "Euros (EUR)",
    "CAD": "Dólares canadienses (CAD)", "Cripto": "Cripto", "Mixto": "Mixto",
    "No cobra": "No cobra",
}
AREA_ORDER = ["desarrollo", "arte", "game_design", "management", "ensenanza", "sonido", "marketing",
              "letras", "qa", "rrhh", "esports", "streaming", "otro"]
AREA_LABELS = {
    "desarrollo": "Desarrollo", "arte": "Arte", "game_design": "Game design",
    "management": "Management", "ensenanza": "Enseñanza", "sonido": "Sonido",
    "marketing": "Marketing", "letras": "Letras", "qa": "QA", "rrhh": "RRHH",
    "esports": "Esports", "streaming": "Streaming", "otro": "Otro",
}
GENDER_ORDER = ["mujer_cis", "varon_cis", "no_binario", "mujer_trans", "varon_trans", "prefiero_no_decir", "otro"]
GENDER_LABELS = {
    "mujer_cis": "Mujer cis", "varon_cis": "Varón cis", "no_binario": "No binario",
    "mujer_trans": "Mujer trans", "varon_trans": "Varón trans",
    "prefiero_no_decir": "No dice", "otro": "Otro",
}
CONTRACT_ORDER = ["sin_contrato", "indeterminado", "proyecto", "plazo_fijo"]
CONTRACT_LABELS = {
    "sin_contrato": "Sin contrato", "indeterminado": "Indeterminado",
    "proyecto": "Por proyecto", "plazo_fijo": "Plazo fijo",
}
LEADERSHIP_ORDER = ["varones", "mujeres", "otras", "balanceado", "no_sabe", "no_aplica"]
LEADERSHIP_LABELS = {
    "varones": "Varones", "mujeres": "Mujeres", "otras": "Otras identidades",
    "balanceado": "Balanceado", "no_sabe": "No sabe", "no_aplica": "No aplica",
}
PROTOCOL_ORDER = ["si", "no", "no_sabe"]
PROTOCOL_LABELS = {"si": "Sí", "no": "No", "no_sabe": "No sabe"}
GAMEJAM_ORDER = ["no", "1_2", "3_5", "6_mas"]
GAMEJAM_LABELS = {"no": "No participé", "1_2": "1 o 2", "3_5": "3 a 5", "6_mas": "6 o más"}
PUBLISHED_ORDER = ["no", "dependencia", "independiente", "ambos"]
PUBLISHED_LABELS = {
    "no": "No", "dependencia": "Relación de dependencia",
    "independiente": "Independiente", "ambos": "Ambos",
}
INCOME_ORDER = ["no_ingresos", "no_participo", "esporadicos", "regulares"]
INCOME_LABELS = {
    "no_ingresos": "Sin ingresos", "no_participo": "No participó",
    "esporadicos": "Esporádicos", "regulares": "Regulares",
}
MOTIVE_LABELS = {
    "diferencia_jerarquia": "Diferencia de jerarquía",
    "genero": "Género",
    "expresion_genero": "Expresión de género",
    "discapacidad": "Discapacidad",
    "etnia": "Etnia",
    "orientacion_sexual": "Orientación sexual",
    "otro": "Otro",
    "general": "General",
    "agresion_jefes": "Agresión de jefes",
    "agresion_clientes": "Agresión de clientes",
    "agresion_companeros": "Agresión de compañeros",
    "amenazas_despido": "Amenazas de despido",
    "acoso_sexual": "Acoso sexual",
    "acoso_moral": "Acoso moral",
}

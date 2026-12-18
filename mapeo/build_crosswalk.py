# -*- coding: utf-8 -*-
"""Genera el crosswalk de columnas de las 5 olas de la encuesta.

Salidas:
  mapeo/crosswalk_completo.csv
  mapeo/crosswalk_nucleo.csv
  mapeo/columnas_sin_mapear.csv
  mapeo/README.md
"""
import csv
import glob
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WAVES = ["2022a", "2022b", "2023", "2024", "2025"]

# Etiquetas recuperadas de las columnas sin encabezado de 2022b.
# En ese export las opciones de las grillas quedaron como valor en una fila.
LABELS_2022B = {
    14: "(Full Time) Relación de dependencia - Empresa Nacional",
    15: "(Part Time) Relación de dependencia - Empresa Nacional",
    16: "(Full Time) Relación de dependencia - Empresa en el Exterior",
    17: "(Part Time) Relación de dependencia - Empresa en el Exterior",
    18: "(Full Time) Freelance o Monotributo",
    19: "(Part Time) Freelance o Monotributo",
    20: "Pasantía (es remunerado)",
    21: "Práctica Profesional (no es remunerado)",
    22: "Otros (texto)",
    24: "Otro (texto)",
    28: "Otra / combinación de moneda (texto)",
    30: "Otro (texto)",
    31: "Artes gráficas",
    32: "Letras",
    33: "Management",
    34: "Desarrollo",
    35: "QA",
    36: "Sonido",
    37: "Enseñanza",
    38: "Esports",
    39: "Streaming / Creación de Contenido",
    40: "RRHH",
    41: "Marketing",
    42: "Otro (texto)",
    45: "Otro (texto)",
    49: "Otro (texto)",
    54: "Otro (texto)",
    59: "Otro (texto)",
    61: "No sufrí ni presencié",
    62: "Diferencia de jerarquía",
    63: "Expresión de género",
    64: "Género",
    65: "Discapacidad",
    66: "Etnia",
    67: "Orientación sexual",
    68: "Otro (texto)",
}


def load_headers():
    files = sorted(
        glob.glob(os.path.join(BASE, "bases de datos", "*.csv")),
        key=lambda p: next(
            (i for i, k in enumerate(["Ene-May", "Jun-Dic", "2023", "2024", "2025"]) if k in os.path.basename(p)),
            9,
        ),
    )
    headers = {}
    for p in files:
        with open(p, encoding="utf-8-sig", newline="") as f:
            h = next(csv.reader(f))
        b = os.path.basename(p)
        wave = "2022a" if "Ene-May" in b else "2022b" if "Jun-Dic" in b else next(k for k in ["2023", "2024", "2025"] if k in b)
        headers[wave] = [c.strip() for c in h]
    return headers


H = load_headers()

# (variable, grupo, tipo, nucleo, {wave: idx | [idx...]}, nota)
M = [
    # ---------------- METADATA ----------------
    ("timestamp", "Metadata", "fecha", False, {"2022a": 0, "2022b": 2, "2023": 0, "2024": 0, "2025": 0}, "Fecha de respuesta."),
    ("id_respuesta", "Metadata", "id", False, {"2022b": 0}, "Solo 2022b."),
    ("estado_respuesta", "Metadata", "categorica", False, {"2022b": 1}, "Solo 2022b."),
    ("tiempo_respuesta", "Metadata", "numerica", False, {"2022b": 3}, "Segundos; solo 2022b."),
    ("puntuacion", "Metadata", "numerica", False, {"2025": 87}, "Solo 2025."),
    ("ola", "Metadata", "derivada", False, {}, "Se agrega en el ETL: 2022a/2022b/2023/2024/2025."),

    # ---------------- PERFIL ----------------
    ("edad", "Perfil", "numerica/categorica", True, {"2022b": 4, "2023": 1, "2024": 1, "2025": 2}, "2022a no pregunta edad. Formatos y rangos pueden diferir."),
    ("genero", "Perfil", "categorica", True, {"2022a": 35, "2022b": 5, "2023": 2, "2024": 2, "2025": 3}, "Categorías no idénticas entre olas; homologar."),
    ("genero_otro", "Perfil", "texto", False, {"2022a": 36}, "Texto libre."),
    ("pronombres", "Perfil", "categorica", False, {"2023": 3, "2024": 3}, "Solo 2023-2024."),
    ("orientacion_sexual", "Perfil", "categorica", False, {"2022a": 37, "2022b": 6, "2023": 4, "2024": 4}, "2025 no la pregunta."),
    ("comunidad_lgtbiq", "Perfil", "texto", False, {"2022a": 38}, "Solo 2022a."),
    ("pais_nacimiento", "Perfil", "categorica", False, {"2025": 6}, "Solo 2025."),
    ("provincia", "Perfil", "categorica", True, {"2022a": 1, "2022b": 7, "2023": 5, "2024": 5, "2025": 4}, "2022a la pregunta como '¿Desde dónde estás trabajando?'."),
    ("localidad", "Perfil", "texto", False, {"2022a": 2, "2022b": 8, "2023": 6, "2024": 6, "2025": 5}, "Texto libre; normalizar contra provincia."),
    ("nivel_educativo", "Perfil", "categorica", True, {"2022a": 3, "2022b": 11, "2023": 7, "2024": 7, "2025": 8}, "Categorías y granularidad distintas."),
    ("estado_educativo", "Perfil", "categorica", False, {"2022a": 4, "2022b": 12, "2023": 8, "2024": 8}, "Completo/incompleto/cursando."),
    ("finalizo_grado", "Perfil", "categorica", False, {"2025": 10}, "Solo 2025."),
    ("personas_a_cargo", "Perfil", "categorica", False, {"2023": 31, "2024": 36, "2025": 7}, "2022 no la pregunta."),

    # ---------------- FORMACIÓN ----------------
    ("formacion_vj", "Formación", "categorica", False, {"2023": 9, "2024": 9, "2025": 9}, "2025 cambia el enfoque ('¿cómo te formaste?'). 2022a/b no tienen equivalente claro."),
    ("tipo_formacion_vj", "Formación", "multi", False, {"2023": 10, "2024": 10}, "Solo 2023-2024."),
    ("institucion_formacion", "Formación", "texto", False, {"2022a": 6, "2022b": 13, "2023": 12, "2024": 12, "2025": 11}, "Texto libre."),
    ("tipo_institucion_vj", "Formación", "categorica", False, {"2023": 11, "2024": 11}, "Pública / privada / ambas."),
    ("instituciones_vj_lista", "Formación", "multi", False, {"2025": 12}, "Solo 2025."),
    ("estado_formacion_vj", "Formación", "categorica", False, {"2023": 13, "2024": 13}, "Solo 2023-2024."),
    ("carrera", "Formación", "texto", False, {"2022a": 5}, "Solo 2022a."),

    # ---------------- TRABAJO ----------------
    ("trabaja_industria", "Trabajo", "categorica", False, {"2024": 14, "2025": 1}, "Solo 2024-2025."),
    ("relacion_trabajo", "Trabajo", "categorica", True, {"2022b": list(range(14, 23)), "2023": 14, "2024": 15, "2025": 15}, "Dependencia vs. freelance/propia actividad. 2025 la separa en una pregunta propia."),
    ("jornada", "Trabajo", "categorica", True, {"2022a": 7, "2022b": list(range(14, 23)), "2023": 14, "2024": 15, "2025": 27}, "Full time / part time. 2022a la mezcla con tipo de contratación."),
    ("modalidad_trabajo", "Trabajo", "multi", False, {"2022a": 7, "2022b": list(range(14, 23)), "2023": 14, "2024": 15}, "2025 no tiene pregunta equivalente; usar relacion_trabajo + jornada."),
    ("modalidad_principal", "Trabajo", "categorica", False, {"2024": 16}, "Solo 2024."),
    ("modalidad_otro", "Trabajo", "texto", False, {"2022b": [22, 24]}, "Solo 2022b: texto libre de 'Otros'."),
    ("presencialidad", "Trabajo", "categorica", True, {"2022b": 23, "2023": 15, "2024": 17, "2025": 26}, "Remoto / híbrido / presencial. 2022a solo la insinúa en col. 7."),
    ("cantidad_trabajos", "Trabajo", "numerica", False, {"2025": 13}, "Solo 2025."),
    ("trabajos_vj", "Trabajo", "numerica", False, {"2025": 14}, "Solo 2025."),
    ("actividad_empresa", "Trabajo", "categorica", False, {"2022a": 30, "2025": 16}, "Categorías distintas; 2025 es texto/categoría más amplia."),
    ("origen_empresa", "Trabajo", "categorica", False, {"2025": 17}, "Solo 2025."),
    ("tamano_empresa", "Trabajo", "categorica", False, {"2022a": 29, "2025": 18}, "Rangos distintos."),
    ("forma_juridica", "Trabajo", "categorica", False, {"2025": 19}, "Solo 2025."),
    ("area_principal", "Trabajo", "categorica", True, {"2023": 19, "2024": 22, "2025": 21}, "2022a/b no tienen área cerrada: se deriva de rol_texto o areas_todas."),
    ("areas_todas", "Trabajo", "multi", True, {"2022b": list(range(31, 43)), "2023": 20, "2024": 21, "2025": 20}, "Multiselección. 2022b son dummies con '1'; 2023/2024 una celda con varios valores; 2025 dummies."),
    ("rol_texto", "Trabajo", "texto", False, {"2022a": 19, "2022b": 43}, "Puesto/rol declarado. Se puede categorizar a áreas con NLP o reglas."),
    ("rol_otro", "Trabajo", "texto", False, {"2022a": 20}, "Solo 2022a: texto libre cuando el rol no estaba en la lista."),
    ("seniority", "Trabajo", "categorica", True, {"2022a": 21, "2022b": 44, "2023": 21, "2024": 23, "2025": 22}, "2022b viene codificado 1-10 sin etiquetas."),
    ("seniority_otro", "Trabajo", "texto", False, {"2022a": 22, "2022b": 45}, "Texto libre."),
    ("anios_experiencia", "Trabajo", "numerica", True, {"2022a": 23, "2022b": 46, "2023": 22, "2024": 24, "2025": 24}, "Numérico; revisar ceros y valores extremos."),
    ("anios_empresa", "Trabajo", "numerica", False, {"2022a": 24}, "Solo 2022a."),
    ("anios_rol", "Trabajo", "numerica", False, {"2022a": 25}, "Solo 2022a."),
    ("antiguedad_industria", "Trabajo", "numerica", False, {"2024": 25, "2025": 25}, "Solo 2024-2025."),
    ("liderazgo", "Trabajo", "categorica", False, {"2025": 23}, "Solo 2025: ¿el puesto implica liderazgo?"),
    ("liderazgo_genero", "Clima", "categorica", False, {"2022b": 58, "2023": 40, "2024": 44, "2025": 66}, "Quién ocupa los puestos de liderazgo. 2022b codificado."),
    ("liderazgo_otro", "Clima", "texto", False, {"2022b": 59}, "Solo 2022b."),
    ("jefe_genero", "Clima", "categorica", False, {"2025": 65}, "Solo 2025."),
    ("pares_genero", "Clima", "categorica", False, {"2025": 67}, "Solo 2025."),
    ("identidad_genero_influye", "Clima", "categorica", False, {"2025": 68}, "Solo 2025."),

    # ---------------- CONTRATO / SALARIO ----------------
    ("tipo_contrato", "Contrato y salario", "categorica", False, {"2025": 29}, "Solo 2025: indeterminado, plazo fijo, proyecto, sin contrato."),
    ("situacion_registro", "Contrato y salario", "categorica", True, {"2022a": 8, "2022b": 29, "2023": 18, "2024": 20, "2025": 30}, "Preguntas distintas (en blanco/negro, deducción, registrado, aportes). No equivalen 1:1."),
    ("aportes_jubilatorios", "Contrato y salario", "categorica", False, {"2025": 30}, "Solo 2025."),
    ("pagos_legales", "Contrato y salario", "multi", False, {"2025": 31}, "Monotributo, autónomo, caja provincial, ninguno. Solo 2025."),
    ("deduccion_impositiva", "Contrato y salario", "categorica", False, {"2023": 18}, "Solo 2023."),
    ("salario_bruto_mensual_ars", "Contrato y salario", "numerica", False, {"2022a": 9, "2022b": 26}, "Mensual bruto en ARS. 2022b también tiene hora neta."),
    ("salario_neto_mensual_ars", "Contrato y salario", "numerica", False, {"2022a": 10}, "Solo 2022a."),
    ("salario_hora_ars", "Contrato y salario", "numerica", False, {"2022b": 25, "2023": 16}, "Hora neta en ARS."),
    ("salario_hora_texto", "Contrato y salario", "texto", False, {"2024": 19, "2025": 59}, "Texto libre con moneda y monto; hay que parsear."),
    ("salario_hora_usd", "Contrato y salario", "numerica", False, {"2025": 60}, "Columna ya normalizada por el equipo, pero contiene #N/A, #REF! y formatos 'usd10,00'. No confiar sin limpiar. Para el resto de olas hay que derivarla."),
    ("salario_hora_usd_derivado", "Contrato y salario", "derivada", True, {}, "Indicador clave para comparar olas. Se construye en el ETL: ARS nominal -> USD con tipo de cambio documentado por ola; 2025:60 sirve de referencia pero requiere limpieza."),
    ("moneda", "Contrato y salario", "categorica", True, {"2022a": 11, "2022b": 27, "2023": 17, "2024": 18, "2025": 57}, "2022a pregunta 'cobro en dólares', no moneda principal."),
    ("moneda_otro", "Contrato y salario", "texto", False, {"2022b": 28}, "Solo 2022b: combinaciones u 'otra' moneda."),
    ("salario_registro_otro", "Contrato y salario", "texto", False, {"2022b": 30}, "Solo 2022b."),
    ("cobro_dolares", "Contrato y salario", "categorica", False, {"2022a": 11}, "Solo 2022a."),
    ("tipo_cambio", "Contrato y salario", "numerica", False, {"2022a": 12}, "Solo 2022a; valor de dólar declarado."),
    ("ajuste_inflacion", "Contrato y salario", "categorica", False, {"2022a": 15}, "Solo 2022a."),
    ("porcentaje_ajuste", "Contrato y salario", "numerica", False, {"2022a": 16}, "Solo 2022a."),
    ("partes_ajuste", "Contrato y salario", "categorica", False, {"2022a": 17}, "Solo 2022a."),
    ("cantidad_partes_ajuste", "Contrato y salario", "numerica", False, {"2022a": 18}, "Solo 2022a."),
    ("bono", "Contrato y salario", "categorica", False, {"2022a": 14}, "Solo 2022a."),
    ("beneficios", "Contrato y salario", "multi", True, {"2022a": [31, 32], "2022b": 50, "2023": 30, "2024": 30, "2025": list(range(32, 54))}, "2022a/b son texto o sí/no; 2023/2024 una celda multivalor; 2025 dummies por beneficio."),
    ("obra_social", "Contrato y salario", "categorica", True, {"2022a": 33, "2022b": 48, "2023": 26, "2024": 26, "2025": [33, 52]}, "2025 separa obra social y prepaga."),
    ("obra_social_otro", "Contrato y salario", "texto", False, {"2022b": 49}, "Solo 2022b."),
    ("vacaciones_pagas", "Contrato y salario", "categorica", False, {"2024": 28, "2025": 35}, "Solo 2024-2025."),
    ("licencias_estudio", "Contrato y salario", "categorica", False, {"2023": 27, "2024": 27, "2025": 40}, "Solo 2023-2025."),
    ("licencias_personales", "Contrato y salario", "categorica", False, {"2024": 29}, "Solo 2024."),
    ("licencia_enfermedad_cargo", "Contrato y salario", "categorica", False, {"2023": 32, "2024": 37, "2025": 41}, "Solo 2023-2025."),
    ("licencia_adopcion", "Contrato y salario", "categorica", False, {"2023": 33, "2024": 38, "2025": 42}, "Solo 2023-2025."),
    ("asignaciones_familiares", "Contrato y salario", "categorica", False, {"2023": 34, "2024": 39, "2025": 43}, "Solo 2023-2025."),
    ("guarderia", "Contrato y salario", "categorica", False, {"2023": 35, "2024": 40, "2025": 44}, "Solo 2023-2025."),
    ("aguinaldo", "Contrato y salario", "categorica", False, {"2025": 32}, "Solo 2025."),
    ("art", "Contrato y salario", "categorica", False, {"2025": 34}, "Solo 2025."),
    ("feriados", "Contrato y salario", "categorica", False, {"2025": 37}, "Solo 2025."),
    ("enfermedad_paga", "Contrato y salario", "categorica", False, {"2025": 38}, "Solo 2025."),
    ("maternidad_paternidad", "Contrato y salario", "categorica", False, {"2025": 39}, "Solo 2025."),
    ("horas_extras", "Contrato y salario", "categorica", False, {"2025": [28, 36]}, "Solo 2025: realiza y si le pagan."),
    ("capacitaciones", "Contrato y salario", "categorica", False, {"2025": 45}, "Solo 2025."),
    ("bonos_beneficio", "Contrato y salario", "categorica", False, {"2025": 46}, "Solo 2025."),
    ("descuentos", "Contrato y salario", "categorica", False, {"2025": 47}, "Solo 2025."),
    ("cumpleanos_libre", "Contrato y salario", "categorica", False, {"2025": 48}, "Solo 2025."),
    ("internet", "Contrato y salario", "categorica", False, {"2025": 49}, "Solo 2025."),
    ("insumos", "Contrato y salario", "categorica", False, {"2025": 50}, "Solo 2025."),
    ("software", "Contrato y salario", "categorica", False, {"2025": 51}, "Solo 2025."),
    ("subsidio_beca", "Contrato y salario", "categorica", False, {"2025": 55}, "Solo 2025."),

    # ---------------- CLIMA ----------------
    ("conformidad_sueldo", "Clima", "ordinal", True, {"2022a": 13, "2022b": 47, "2023": 24, "2024": 32, "2025": 61}, "Escalas no idénticas: revisar 1-5 vs categorías."),
    ("conformidad_contratacion", "Clima", "ordinal", False, {"2023": 23, "2024": 31, "2025": 54}, "Solo 2023-2025."),
    ("reconocimiento_creditos", "Clima", "ordinal", False, {"2022b": 71, "2023": 25, "2024": 33, "2025": 63}, "2022a no la pregunta."),
    ("equidad_salarial", "Clima", "categorica", True, {"2022b": 53, "2023": 38, "2024": 42, "2025": 56}, "2022b codificado 1-3 sin etiquetas."),
    ("equidad_otro", "Clima", "texto", False, {"2022b": 54}, "Solo 2022b."),
    ("diversidad_inclusion", "Clima", "categorica", False, {"2022b": 55, "2023": [39, 46], "2024": 43}, "2023 tiene la pregunta duplicada (39 y 46). 2022b codificado 1-2."),
    ("compromiso_diversidad", "Clima", "ordinal", False, {"2022a": 34, "2022b": 70, "2024": 50}, "Escalas distintas (2022a 1-10; 2022b 1-5; 2024 categórica)."),
    ("protocolo_genero", "Clima", "categorica", False, {"2023": 44, "2024": 48, "2025": 78}, "Solo 2023-2025."),
    ("protocolo_texto", "Clima", "texto", False, {"2023": 45, "2024": 49}, "Solo 2023-2024."),
    ("acciones_diversidad", "Clima", "multi", False, {"2025": 79}, "Solo 2025."),
    ("layoffs_afectado", "Clima", "categorica", False, {"2023": 28, "2024": 34}, "Solo 2023-2024."),
    ("layoffs_texto", "Clima", "texto", False, {"2023": 29, "2024": 35}, "Solo 2023-2024."),
    ("violencia", "Clima", "multi", True, {"2022a": 39, "2022b": list(range(61, 69)), "2023": 41, "2024": 45, "2025": [69] + list(range(70, 77))}, "2022a celda con valores separados por coma; 2022b dummies; 2023 multi; 2024 solo sí/no; 2025 general + 7 dummies."),
    ("violencia_medida", "Clima", "categorica", False, {"2022b": 69, "2023": 42, "2024": 46, "2025": 77}, "2022b es texto libre; el resto categoría."),
    ("violencia_texto", "Clima", "texto", False, {"2022a": 48, "2023": 43, "2024": 47}, "Texto libre."),
    ("violencia_otro", "Clima", "texto", False, {"2022b": 68}, "Solo 2022b."),
    ("temas_maltrato", "Clima", "texto", False, {"2022a": 40}, "Solo 2022a: 3 temas frecuentes."),
    ("discapacidad", "Clima", "categorica", False, {"2022a": 41, "2022b": 56}, "Solo 2022. 2025 solo pregunta discriminación por discapacidad (col. 73)."),
    ("discapacidad_texto", "Clima", "texto", False, {"2022a": [42, 44]}, "Solo 2022a."),
    ("ayuda_discapacidad", "Clima", "categorica", False, {"2022a": 43}, "Solo 2022a."),
    ("accesibilidad", "Clima", "categorica", False, {"2022b": 57}, "Solo 2022b."),
    ("prejuicios", "Clima", "categorica", False, {"2022a": 45}, "Solo 2022a."),
    ("conciliacion", "Clima", "categorica", False, {"2025": 64}, "Solo 2025."),
    ("cuidado_oportunidades", "Clima", "categorica", False, {"2023": 36, "2024": 41, "2025": 62}, "Solo 2023-2025."),
    ("comunidad", "Clima", "categorica", False, {"2025": [80, 81]}, "Solo 2025."),
    ("comunidad_palabra", "Clima", "texto", False, {"2025": 82}, "Solo 2025."),
    ("game_jam", "Clima", "categorica", False, {"2025": 83}, "Solo 2025."),
    ("juegos_publicados", "Clima", "categorica", False, {"2025": 84}, "Solo 2025."),
    ("ingresos_publicacion", "Clima", "categorica", False, {"2025": 85}, "Solo 2025."),

    # ---------------- TEXTO / OTROS ----------------
    ("comentario_final", "Texto", "texto", False, {"2022a": 46, "2022b": 73, "2023": 47, "2024": 51, "2025": 86}, "Texto libre; no usar para gráficos sin clasificar."),
    ("empresa_nombre", "Texto", "texto", False, {"2022a": 27}, "Solo 2022a; dato sensible."),
    ("plataformas", "Texto", "multi", False, {"2022a": 26}, "Solo 2022a."),
    ("plataformas_otro", "Texto", "texto", False, {"2022a": 47}, "Solo 2022a: plataformas no listadas."),
    ("califico_empresa", "Texto", "categorica", False, {"2022a": [28, 50]}, "Solo 2022a; dos preguntas parecidas."),
    ("recomendacion", "Texto", "texto", False, {"2023": 37}, "Solo 2023."),
    ("respuestas_originales", "Texto", "texto", False, {"2025": 58}, "Solo 2025."),
]

# Columnas que no son datos (encabezados de sección, instrucciones, gracias).
IGNORAR = {
    "2022a": [49],  # duplicada y vacía
    "2022b": [9, 10, 51, 52, 60, 72],  # secciones / instrucciones / agradecimiento / pregunta vacía
    "2023": [],
    "2024": [],
    "2025": [],
}


def header_for(wave, idx):
    if wave == "2022b" and idx in LABELS_2022B:
        return LABELS_2022B[idx]
    return H[wave][idx]


def cell(wave, ref):
    if ref is None:
        return "—"
    refs = ref if isinstance(ref, list) else [ref]
    parts = []
    for i in refs:
        label = " ".join(header_for(wave, i).split()) or "(sin encabezado)"
        parts.append(f"{i}: {label}")
    return " | ".join(parts)


def ref_mark(ref):
    if ref is None:
        return "—"
    refs = ref if isinstance(ref, list) else [ref]
    if len(refs) == 1:
        return f"✓ {refs[0]}"
    if refs == list(range(refs[0], refs[-1] + 1)):
        return f"✓ {refs[0]}–{refs[-1]}"
    return "✓ " + ", ".join(str(x) for x in refs)


def short(s, n=78):
    s = " ".join(s.split())
    return s if len(s) <= n else s[: n - 1] + "…"


def build():
    rows = []
    used = {w: set() for w in WAVES}
    for variable, grupo, tipo, nucleo, cols, nota in M:
        row = {
            "variable": variable,
            "grupo": grupo,
            "tipo": tipo,
            "nucleo": "sí" if nucleo else "no",
            "nota": nota,
        }
        for w in WAVES:
            ref = cols.get(w)
            row[w] = cell(w, ref)
            if ref is not None:
                for i in (ref if isinstance(ref, list) else [ref]):
                    used[w].add(i)
        rows.append(row)

    for w in WAVES:
        for i in IGNORAR[w]:
            used[w].add(i)

    os.makedirs(os.path.join(BASE, "mapeo"), exist_ok=True)
    fields = ["variable", "grupo", "tipo", "nucleo", "2022a", "2022b", "2023", "2024", "2025", "nota"]

    def write_csv(name, data):
        with open(os.path.join(BASE, "mapeo", name), "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(data)

    write_csv("crosswalk_completo.csv", rows)
    write_csv("crosswalk_nucleo.csv", [r for r in rows if r["nucleo"] == "sí"])

    refs_by_var = {variable: cols for variable, _g, _t, _n, cols, _nota in M}

    # Markdown: tabla resumen del núcleo
    md = ["# Núcleo comparable entre olas\n"]
    md.append("Variables con presencia en al menos 4 olas o centrales para la comparación. "
              "El número es el índice de columna en el CSV original; el detalle completo está en "
              "`crosswalk_completo.md` y `crosswalk_completo.csv`.\n")
    md.append("| Variable | 2022a | 2022b | 2023 | 2024 | 2025 | Nota |")
    md.append("|---|---|---|---|---|---|---|")
    for r in rows:
        if r["nucleo"] != "sí":
            continue
        refs = refs_by_var[r["variable"]]
        if r["tipo"] == "derivada":
            marks = ["derivada"] * len(WAVES)
        else:
            marks = [ref_mark(refs.get(w)) for w in WAVES]
        md.append(f"| `{r['variable']}` | " + " | ".join(marks) + f" | {r['nota']} |")
    with open(os.path.join(BASE, "mapeo", "crosswalk_nucleo.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    # Markdown: detalle completo por grupo
    md = ["# Crosswalk completo de columnas\n"]
    md.append("Una fila por variable canónica. Entre corchetes va el índice de la columna original "
              "y el encabezado recortado. `—` significa que la ola no tiene esa variable.\n")
    current = None
    for r in rows:
        if r["grupo"] != current:
            current = r["grupo"]
            md.append(f"\n## {current}\n")
        md.append(f"### `{r['variable']}` · {r['tipo']} · núcleo: {r['nucleo']}")
        md.append(f"{r['nota']}\n")
        refs = refs_by_var[r["variable"]]
        if r["tipo"] == "derivada":
            md.append("- **Todas las olas**: derivada en el ETL (no hay una columna fuente única)")
        for w in WAVES:
            ref = refs.get(w)
            if ref is None:
                continue
            items = ref if isinstance(ref, list) else [ref]
            labels = []
            for i in items:
                label = short(header_for(w, i), 90) or "(sin encabezado)"
                labels.append(f"[{i}] {label}")
            md.append(f"- **{w}**: " + " · ".join(labels))
        md.append("")
    with open(os.path.join(BASE, "mapeo", "crosswalk_completo.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))

    missing = []
    for w in WAVES:
        for i in range(len(H[w])):
            if i not in used[w]:
                missing.append({"ola": w, "idx": i, "columna": H[w][i]})
    with open(os.path.join(BASE, "mapeo", "columnas_sin_mapear.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["ola", "idx", "columna"])
        w.writeheader()
        w.writerows(missing)

    # README
    total = {w: len(H[w]) for w in WAVES}
    mapeadas = {w: len(used[w]) for w in WAVES}
    nucleo = [r for r in rows if r["nucleo"] == "sí"]
    lines = []
    lines.append("# Mapeo de columnas entre olas\n")
    lines.append("Generado por `mapeo/build_crosswalk.py` a partir de los CSV de `bases de datos/`.\n")
    lines.append("## Cobertura\n")
    lines.append("| Ola | Columnas | Mapeadas/ignoradas | Sin mapear |")
    lines.append("|---|---:|---:|---:|")
    for w in WAVES:
        lines.append(f"| {w} | {total[w]} | {mapeadas[w]} | {total[w] - mapeadas[w]} |")
    lines.append("")
    lines.append("## Núcleo comparable\n")
    lines.append("Variables marcadas `nucleo = sí`, presentes en al menos 4 olas o centrales para la comparación:\n")
    lines.append("| Variable | 2022a | 2022b | 2023 | 2024 | 2025 |")
    lines.append("|---|---|---|---|---|---|")
    for r in nucleo:
        marks = []
        for w in WAVES:
            if r["tipo"] == "derivada":
                marks.append("derivada")
            else:
                marks.append("sí" if r[w] != "—" else "—")
        lines.append(f"| `{r['variable']}` | " + " | ".join(marks) + " |")
    lines.append("")
    lines.append("## Advertencias de calidad\n")
    lines.append("1. **2022b tiene 8 preguntas codificadas con números sin etiqueta**: `forma de trabajo` (col. 23), `salario lo percibís` (29), `nivel de trabajo` (44), `obra social` (48), `equidad` (53), `diversidad` (55), `liderazgo` (58) y `compromiso` (70). La de compromiso es 1–5 y se puede interpretar; las otras siete necesitan el formulario original o una inferencia documentada desde 2023/2024.")
    lines.append("2. **2022b tiene 33 columnas sin encabezado**: 26 son opciones de grillas de Google Forms y 7 son textos de 'Otro'. Las opciones se recuperaron del único valor distinto de `1` en cada columna y están en `LABELS_2022B` dentro del script.")
    lines.append("3. **Salarios**: cada ola mide algo distinto (mensual bruto, mensual neto, hora neta ARS, texto libre, USD normalizado). La columna `2025:60` ya viene normalizada pero trae `#N/A`, `#REF!` y formatos `usd10,00`. No se puede comparar salario entre olas sin una metodología explícita de tipo de cambio e inflación.")
    lines.append("4. **Escalas de conformidad** no idénticas entre olas. Hay que homologar antes de graficar tendencias.")
    lines.append("5. **2022a tiene 54 respuestas** y no pregunta edad; mostrarla aparte o con marca de muestra chica.")
    lines.append("6. **2023 tiene una pregunta duplicada** de diversidad/inclusión (cols. 39 y 46).")
    lines.append("7. **Multiselección**: 2022b usa dummies `1`; 2023/2024 usan una celda con varios valores; 2025 usa dummies `Sí/No`. El ETL debe normalizar a una tabla larga `(id, ola, variable, opcion)`.")
    lines.append("8. **2022a no tiene área cerrada ni edad**; para comparar áreas hay que categorizar `rol_texto` (texto libre) o usar solo 2022b–2025.")
    lines.append("")
    lines.append("## Decisiones pendientes antes del ETL\n")
    lines.append("- **Salario**: definir si se compara en ARS nominal, ARS real (IPC) o USD (¿oficial, MEP, blue?) y con qué fecha de conversión por ola.")
    lines.append("- **Edad**: homologar a bandas etarias comunes (2022a no tiene edad).")
    lines.append("- **Género**: definir categorías mínimas comunes (mujer cis, varón cis, no binario, otro) y qué hacer con las categorías específicas de cada ola.")
    lines.append("- **Áreas**: definir una taxonomía única (arte, desarrollo, diseño, producción, QA, audio, marketing, comunidad, etc.) y mapear las categorías de cada ola.")
    lines.append("- **2022b**: conseguir el formulario original o aceptar y documentar los supuestos de decodificación.")
    lines.append("- **N mínimo**: decidir si 2022a (n=54) entra en las tendencias o se muestra como punto aparte.")
    lines.append("")
    lines.append("## Archivos\n")
    lines.append("- `crosswalk_completo.csv`: todas las variables, con columna e índice por ola.")
    lines.append("- `crosswalk_completo.md`: la misma información en formato legible, agrupada por tema.")
    lines.append("- `crosswalk_nucleo.csv` / `.md`: solo las variables del núcleo comparable.")
    lines.append("- `columnas_sin_mapear.csv`: control de cobertura (debería quedar vacío salvo secciones).")
    lines.append("- `headers_por_ola.txt`: encabezados crudos con índice.")
    lines.append("- `build_crosswalk.py`: script reproducible que genera todo lo anterior.")
    with open(os.path.join(BASE, "mapeo", "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print("variables:", len(rows), "| nucleo:", len(nucleo))
    print("cobertura:", {w: f"{mapeadas[w]}/{total[w]}" for w in WAVES})
    print("sin mapear:", len(missing))
    for m in missing:
        print("  ", m["ola"], m["idx"], m["columna"][:80])


if __name__ == "__main__":
    build()

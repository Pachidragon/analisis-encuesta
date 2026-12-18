# Mapeo de columnas entre olas

Generado por `mapeo/build_crosswalk.py` a partir de los CSV de `bases de datos/`.

## Cobertura

| Ola | Columnas | Mapeadas/ignoradas | Sin mapear |
|---|---:|---:|---:|
| 2022a | 51 | 51 | 0 |
| 2022b | 74 | 74 | 0 |
| 2023 | 48 | 48 | 0 |
| 2024 | 52 | 52 | 0 |
| 2025 | 88 | 88 | 0 |

## Núcleo comparable

Variables marcadas `nucleo = sí`, presentes en al menos 4 olas o centrales para la comparación:

| Variable | 2022a | 2022b | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|
| `edad` | — | sí | sí | sí | sí |
| `genero` | sí | sí | sí | sí | sí |
| `provincia` | sí | sí | sí | sí | sí |
| `nivel_educativo` | sí | sí | sí | sí | sí |
| `relacion_trabajo` | — | sí | sí | sí | sí |
| `jornada` | sí | sí | sí | sí | sí |
| `presencialidad` | — | sí | sí | sí | sí |
| `area_principal` | — | — | sí | sí | sí |
| `areas_todas` | — | sí | sí | sí | sí |
| `seniority` | sí | sí | sí | sí | sí |
| `anios_experiencia` | sí | sí | sí | sí | sí |
| `situacion_registro` | sí | sí | sí | sí | sí |
| `salario_hora_usd_derivado` | derivada | derivada | derivada | derivada | derivada |
| `moneda` | sí | sí | sí | sí | sí |
| `beneficios` | sí | sí | sí | sí | sí |
| `obra_social` | sí | sí | sí | sí | sí |
| `conformidad_sueldo` | sí | sí | sí | sí | sí |
| `equidad_salarial` | — | sí | sí | sí | sí |
| `violencia` | sí | sí | sí | sí | sí |

## Advertencias de calidad

1. **2022b tiene 8 preguntas codificadas con números sin etiqueta**: `forma de trabajo` (col. 23), `salario lo percibís` (29), `nivel de trabajo` (44), `obra social` (48), `equidad` (53), `diversidad` (55), `liderazgo` (58) y `compromiso` (70). La de compromiso es 1–5 y se puede interpretar; las otras siete necesitan el formulario original o una inferencia documentada desde 2023/2024.
2. **2022b tiene 33 columnas sin encabezado**: 26 son opciones de grillas de Google Forms y 7 son textos de 'Otro'. Las opciones se recuperaron del único valor distinto de `1` en cada columna y están en `LABELS_2022B` dentro del script.
3. **Salarios**: cada ola mide algo distinto (mensual bruto, mensual neto, hora neta ARS, texto libre, USD normalizado). La columna `2025:60` ya viene normalizada pero trae `#N/A`, `#REF!` y formatos `usd10,00`. No se puede comparar salario entre olas sin una metodología explícita de tipo de cambio e inflación.
4. **Escalas de conformidad** no idénticas entre olas. Hay que homologar antes de graficar tendencias.
5. **2022a tiene 54 respuestas** y no pregunta edad; mostrarla aparte o con marca de muestra chica.
6. **2023 tiene una pregunta duplicada** de diversidad/inclusión (cols. 39 y 46).
7. **Multiselección**: 2022b usa dummies `1`; 2023/2024 usan una celda con varios valores; 2025 usa dummies `Sí/No`. El ETL debe normalizar a una tabla larga `(id, ola, variable, opcion)`.
8. **2022a no tiene área cerrada ni edad**; para comparar áreas hay que categorizar `rol_texto` (texto libre) o usar solo 2022b–2025.

## Decisiones pendientes antes del ETL

- **Salario**: definir si se compara en ARS nominal, ARS real (IPC) o USD (¿oficial, MEP, blue?) y con qué fecha de conversión por ola.
- **Edad**: homologar a bandas etarias comunes (2022a no tiene edad).
- **Género**: definir categorías mínimas comunes (mujer cis, varón cis, no binario, otro) y qué hacer con las categorías específicas de cada ola.
- **Áreas**: definir una taxonomía única (arte, desarrollo, diseño, producción, QA, audio, marketing, comunidad, etc.) y mapear las categorías de cada ola.
- **2022b**: conseguir el formulario original o aceptar y documentar los supuestos de decodificación.
- **N mínimo**: decidir si 2022a (n=54) entra en las tendencias o se muestra como punto aparte.

## Archivos

- `crosswalk_completo.csv`: todas las variables, con columna e índice por ola.
- `crosswalk_completo.md`: la misma información en formato legible, agrupada por tema.
- `crosswalk_nucleo.csv` / `.md`: solo las variables del núcleo comparable.
- `columnas_sin_mapear.csv`: control de cobertura (debería quedar vacío salvo secciones).
- `headers_por_ola.txt`: encabezados crudos con índice.
- `build_crosswalk.py`: script reproducible que genera todo lo anterior.
# Reporte de calidad del dataset

Versión: `0.6.1`. Generado por `python -m etl.run_all`.

## Cobertura por ola

| Ola | Respuestas | Trabaja | Trabajo reciente | No trabaja | No sabe | Completas |
|---|---:|---:|---:|---:|---:|---:|
| 2022a | 54 | 53 | 0 | 1 | 0 | 54 |
| 2022b | 434 | 263 | 0 | 0 | 171 | 228 |
| 2023 | 229 | 224 | 0 | 5 | 0 | 229 |
| 2024 | 610 | 476 | 0 | 134 | 0 | 610 |
| 2025 | 501 | 373 | 45 | 83 | 0 | 501 |

## Cobertura de salario (base de análisis)

Base de análisis: `situacion_laboral` en `trabaja` o `trabajo_reciente`. Las respuestas totales incluyen a quienes no trabajan en la industria.

| Ola | Respuestas | Base análisis | Con salario limpio (oficial) | % sobre base | Outliers | Sin dato | No salario | No parseable | Otra moneda |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2022a | 54 | 53 | 45 | 84.9% | 7 | 1 | 0 | 0 | 0 |
| 2022b | 434 | 263 | 127 | 48.3% | 109 | 2 | 25 | 0 | 0 |
| 2023 | 229 | 224 | 98 | 43.8% | 111 | 0 | 15 | 0 | 0 |
| 2024 | 610 | 476 | 383 | 80.5% | 51 | 19 | 23 | 0 | 0 |
| 2025 | 501 | 418 | 296 | 70.8% | 59 | 63 | 0 | 0 | 0 |

## Resumen de salario limpio (USD/hora)

| Ola | n | Mediana | P10 | P90 |
|---|---:|---:|---:|---:|
| 2022a | 45 | 5.12 | 2.15 | 11.01 |
| 2022b | 127 | 8.37 | 2.08 | 43.75 |
| 2023 | 98 | 5.90 | 1.04 | 46.09 |
| 2024 | 383 | 8.00 | 3.17 | 25.00 |
| 2025 | 296 | 9.37 | 3.76 | 24.20 |

## Missingness de variables clave (base de análisis)

| Variable | 2022a | 2022b | 2023 | 2024 | 2025 |
|---|---:|---:|---:|---:|---:|
| `edad` | 53/53 | 1/263 | 1/224 | 0/476 | 0/418 |
| `genero_h` | 0/53 | 263/263 | 0/224 | 0/476 | 0/418 |
| `provincia_h` | 0/53 | 263/263 | 0/224 | 0/476 | 0/418 |
| `nivel_educativo_h` | 0/53 | 263/263 | 0/224 | 0/476 | 0/418 |
| `relacion_trabajo_h` | 0/53 | 23/263 | 0/224 | 0/476 | 0/418 |
| `jornada_h` | 18/53 | 29/263 | 3/224 | 20/476 | 0/418 |
| `presencialidad_h` | 53/53 | 5/263 | 0/224 | 0/476 | 0/418 |
| `area_principal_h` | 53/53 | 263/263 | 3/224 | 15/476 | 2/418 |
| `seniority_h` | 0/53 | 263/263 | 0/224 | 0/476 | 0/418 |
| `anios_experiencia` | 0/53 | 2/263 | 1/224 | 1/476 | 0/418 |
| `situacion_registro_h` | 0/53 | 16/263 | 0/224 | 0/476 | 0/418 |
| `moneda` | 0/53 | 263/263 | 0/224 | 4/476 | 7/418 |
| `conformidad_sueldo_1_5` | 0/53 | 12/263 | 1/224 | 0/476 | 0/418 |
| `equidad_salarial_h` | 53/53 | 44/263 | 0/224 | 0/476 | 0/418 |
| `obra_social_h` | 0/53 | 7/263 | 2/224 | 12/476 | 0/418 |

## Notas de calidad

- **2022b**: 434 filas, de las cuales 228 son `Completed`, 205 `Started` y 71 están vacías. Las preguntas de género, provincia, educación, seniority y moneda están codificadas sin etiquetas: se publica el código en `genero` y se dejan vacías las versiones homologadas.
- **2022b**: el salario bruto mensual (col. 26) es una banda codificada 1-11, no un monto. Se usa el neto por hora (col. 25).
- **2022b / 2023**: la pregunta pide sueldo por hora, pero una parte de las respuestas cargó el sueldo mensual. Esos valores quedan como `outlier` y se excluyen de `*_clean`; no se convierten por assumption.
- **2024 / 2025**: cuando el texto libre no trae moneda, se usa como pista la moneda principal declarada en la ola. Si el monto sigue siendo implausible, se marca `outlier`.
- **2022a**: n=54, no pregunta edad ni área cerrada. Se incluye como punto de contexto, no de tendencia.
- **Salario**: todo se convierte con dólar oficial. No se imputan valores. Los outliers (fuera del rango de la ola: 0,5-200 en 2022a; 0,5-100 en 2022b/2023; 0,5-300 en 2024/2025) se marcan y se excluyen de las columnas `*_clean`. La columna 60 de 2025 se conserva como referencia, pero no se usa para el cálculo.
- **Denominadores**: esta tabla de cobertura, el resumen salarial y la missingness se calculan sobre la base de análisis (`situacion_laboral` en `trabaja` o `trabajo_reciente`). Las respuestas totales de 2024 y 2025 incluyen personas que no trabajan en la industria; para otros cálculos usar `trabaja_industria` o `situacion_laboral`. Los porcentajes sobre la base se ven más altos que sobre el total de respuestas (por ejemplo, 2025: 296/418 = 70.8% sobre base contra 296/501 = 59.1% sobre todas las respuestas).

## Tipos de cambio usados

| Ola | Período | Oficial (ARS/USD) | EUR/USD |
|---|---|---:|---:|
| 2022a | 2022-05-06 a 2022-06-17 | 124.93 | 1.0592 |
| 2022b | 2022-12-12 a 2023-01-11 | 183.32 | 1.0625 |
| 2023 | 2023-08-07 a 2023-09-29 | 357.96 | 1.0786 |
| 2024 | 2024-10-01 a 2024-11-20 | 1007.43 | 1.0823 |
| 2025 | 2025-11-04 a 2025-12-16 | 1456.51 | 1.1607 |
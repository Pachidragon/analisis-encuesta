# Núcleo comparable entre olas

Variables con presencia en al menos 4 olas o centrales para la comparación. El número es el índice de columna en el CSV original; el detalle completo está en `crosswalk_completo.md` y `crosswalk_completo.csv`.

| Variable | 2022a | 2022b | 2023 | 2024 | 2025 | Nota |
|---|---|---|---|---|---|---|
| `edad` | — | ✓ 4 | ✓ 1 | ✓ 1 | ✓ 2 | 2022a no pregunta edad. Formatos y rangos pueden diferir. |
| `genero` | ✓ 35 | ✓ 5 | ✓ 2 | ✓ 2 | ✓ 3 | Categorías no idénticas entre olas; homologar. |
| `provincia` | ✓ 1 | ✓ 7 | ✓ 5 | ✓ 5 | ✓ 4 | 2022a la pregunta como '¿Desde dónde estás trabajando?'. |
| `nivel_educativo` | ✓ 3 | ✓ 11 | ✓ 7 | ✓ 7 | ✓ 8 | Categorías y granularidad distintas. |
| `relacion_trabajo` | — | ✓ 14–22 | ✓ 14 | ✓ 15 | ✓ 15 | Dependencia vs. freelance/propia actividad. 2025 la separa en una pregunta propia. |
| `jornada` | ✓ 7 | ✓ 14–22 | ✓ 14 | ✓ 15 | ✓ 27 | Full time / part time. 2022a la mezcla con tipo de contratación. |
| `presencialidad` | — | ✓ 23 | ✓ 15 | ✓ 17 | ✓ 26 | Remoto / híbrido / presencial. 2022a solo la insinúa en col. 7. |
| `area_principal` | — | — | ✓ 19 | ✓ 22 | ✓ 21 | 2022a/b no tienen área cerrada: se deriva de rol_texto o areas_todas. |
| `areas_todas` | — | ✓ 31–42 | ✓ 20 | ✓ 21 | ✓ 20 | Multiselección. 2022b son dummies con '1'; 2023/2024 una celda con varios valores; 2025 dummies. |
| `seniority` | ✓ 21 | ✓ 44 | ✓ 21 | ✓ 23 | ✓ 22 | 2022b viene codificado 1-10 sin etiquetas. |
| `anios_experiencia` | ✓ 23 | ✓ 46 | ✓ 22 | ✓ 24 | ✓ 24 | Numérico; revisar ceros y valores extremos. |
| `situacion_registro` | ✓ 8 | ✓ 29 | ✓ 18 | ✓ 20 | ✓ 30 | Preguntas distintas (en blanco/negro, deducción, registrado, aportes). No equivalen 1:1. |
| `salario_hora_usd_derivado` | derivada | derivada | derivada | derivada | derivada | Indicador clave para comparar olas. Se construye en el ETL: ARS nominal -> USD con tipo de cambio documentado por ola; 2025:60 sirve de referencia pero requiere limpieza. |
| `moneda` | ✓ 11 | ✓ 27 | ✓ 17 | ✓ 18 | ✓ 57 | 2022a pregunta 'cobro en dólares', no moneda principal. |
| `beneficios` | ✓ 31–32 | ✓ 50 | ✓ 30 | ✓ 30 | ✓ 32–53 | 2022a/b son texto o sí/no; 2023/2024 una celda multivalor; 2025 dummies por beneficio. |
| `obra_social` | ✓ 33 | ✓ 48 | ✓ 26 | ✓ 26 | ✓ 33, 52 | 2025 separa obra social y prepaga. |
| `conformidad_sueldo` | ✓ 13 | ✓ 47 | ✓ 24 | ✓ 32 | ✓ 61 | Escalas no idénticas: revisar 1-5 vs categorías. |
| `equidad_salarial` | — | ✓ 53 | ✓ 38 | ✓ 42 | ✓ 56 | 2022b codificado 1-3 sin etiquetas. |
| `violencia` | ✓ 39 | ✓ 61–68 | ✓ 41 | ✓ 45 | ✓ 69–76 | 2022a celda con valores separados por coma; 2022b dummies; 2023 multi; 2024 solo sí/no; 2025 general + 7 dummies. |
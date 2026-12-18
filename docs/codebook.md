# Codebook del dataset público

Una fila por variable publicada. El dataset completo está en `data/encuesta_wigar_wide.csv`.

| Variable | Etiqueta | Grupo | Tipo | Valores | Olas | Nota |
|---|---|---|---|---|---|---|
| `resp_id` | Identificador anónimo de respuesta | Metadata | id | ola + consecutivo | todas | Se genera por orden de fila. No permite reidentificar personas. |
| `ola` | Ola de la encuesta | Metadata | categorica | 2022a \| 2022b \| 2023 \| 2024 \| 2025 | todas | 2022a = Ene-May 2022; 2022b = Jun-Dic 2022. |
| `calidad_ola` | Calidad global de la ola | Metadata | categorica | alta \| media \| baja | todas | baja: 2022a (n=54, sin edad ni área). media: 2022b (incompletas, codificadas). |
| `respuesta_completa` | Respuesta completa | Metadata | booleano | true \| false | todas | En 2022b marca Completed. En el resto todas las filas son envíos completos. |
| `trabaja_industria` | Trabaja o trabajó en la industria | Trabajo | booleano | true \| false \| vacío | todas | En 2025 incluye a quienes trabajaron en los últimos 6 meses; ver situacion_laboral. |
| `situacion_laboral` | Situación laboral | Trabajo | categorica | trabaja \| trabajo_reciente \| no_trabaja \| no_sabe | todas | trabajo_reciente solo existe en 2025. |
| `edad` | Edad en años | Perfil | numerica | 14-100 | 2022b-2025 | 2022a no pregunta edad. Valores fuera de rango se descartan. |
| `grupo_etario` | Grupo etario | Perfil | categorica | <25 \| 25-29 \| 30-34 \| 35-39 \| 40-44 \| 45+ | 2022b-2025 | Derivado de edad. |
| `genero` | Género declarado (categoría) | Perfil | texto | categorías reconocidas \| otro | 2022a \| 2023 \| 2024 \| 2025 | Solo se publican categorías reconocidas; los textos libres se agrupan en 'otro'. En 2022b se publica 'codigo_N'. |
| `genero_h` | Género homologado | Perfil | categorica | mujer_cis \| mujer_trans \| varon_cis \| varon_trans \| no_binario \| prefiero_no_decir \| otro | 2022a \| 2023 \| 2024 \| 2025 | 2022b queda vacío: la pregunta está codificada sin etiquetas. |
| `provincia_h` | Provincia homologada | Perfil | categorica | CABA \| Buenos Aires \| Córdoba \| ... \| Exterior | 2022a \| 2023 \| 2024 \| 2025 | 2022b queda vacío: la pregunta está codificada sin etiquetas. |
| `nivel_educativo_h` | Máximo nivel educativo | Perfil | categorica | secundario \| terciario \| universitario \| terciario_universitario \| posgrado \| primario \| otro | 2022a \| 2023 \| 2024 \| 2025 | 2022b queda vacío: la pregunta está codificada sin etiquetas. 2025 usa una opción combinada terciario/universitario. |
| `estado_educativo_h` | Estado del nivel educativo | Perfil | categorica | completo \| incompleto \| cursando \| vacío | 2022a \| 2023 \| 2024 \| 2025 | Se toma del texto cuando está disponible. |
| `estado_formacion_vj_h` | Estado de la formación de grado en videojuegos | Perfil | categorica | completa \| en_curso \| interrumpida \| no_aplica \| vacío | 2023 \| 2024 \| 2025 | 2023-2024: estado de la formación específica en videojuegos; 2025: ¿finalizaste la carrera de grado? Vacío en 2022a/2022b. |
| `tipo_institucion_formacion_h` | Tipo de institución de formación | Perfil | categorica | publica \| privada \| mixta \| no_aplica \| vacío | 2025 | Solo 2025. La institución específica no se publica en microdatos; el listado agregado está en data/instituciones_formacion_2025.csv. |
| `personas_a_cargo` | Tiene personas a cargo | Perfil | booleano | true \| false \| vacío | 2023 \| 2024 \| 2025 | No se pregunta en 2022. |
| `relacion_trabajo_h` | Relación de trabajo | Trabajo | categorica | dependencia \| freelance \| mixto \| pasantia \| practica \| otro \| no_aplica | todas | 2022a mezcla modalidad y jornada; 2022b usa dummies. |
| `jornada_h` | Jornada | Trabajo | categorica | full_time \| part_time \| mixto \| vacío | todas | 2025 la pregunta por separado. |
| `presencialidad_h` | Presencialidad | Trabajo | categorica | remoto \| hibrido \| presencial \| no_aplica \| vacío | 2022b-2025 | 2022b está codificada; se infiere 1=remoto, 2=híbrido, 3=presencial, 4=no aplica. |
| `area_principal_h` | Área principal | Trabajo | categorica | desarrollo \| arte \| game_design \| management \| sonido \| qa \| ensenanza \| marketing \| rrhh \| esports \| streaming \| letras \| otro | 2023-2025 | 2022a no tiene área cerrada; 2022b solo tiene áreas múltiples. |
| `seniority_h` | Seniority | Trabajo | categorica | trainee \| junior \| semi_senior \| senior \| lead \| direccion \| no_aplica \| otro | 2022a \| 2023 \| 2024 \| 2025 | 2022b queda vacío: la pregunta está codificada sin etiquetas. |
| `liderazgo_h` | Liderazgo del puesto | Trabajo | categorica | no \| lider \| manager \| direccion | 2025 | No se pregunta igual en olas anteriores. |
| `liderazgo_genero_h` | Quién ocupa los puestos de liderazgo | Condiciones | categorica | varones \| mujeres \| otras \| balanceado \| no_sabe \| no_aplica | 2023 \| 2024 \| 2025 | 2022b está codificado sin etiquetas y queda vacío. |
| `anios_experiencia` | Años de experiencia en el área | Trabajo | numerica | 0-60 | todas | Valores fuera de rango se descartan. |
| `antiguedad_industria` | Años de antigüedad en la industria | Trabajo | numerica | 0-60 | 2024 \| 2025 | No se pregunta en 2022-2023. |
| `situacion_registro_h` | Situación de registro | Contrato | categorica | registrado \| parcial \| no_registrado \| no_sabe \| no_aplica | todas | Cada ola lo mide distinto; 2022b codificado 1=registrado, 2=no, 3=parcial. |
| `tipo_contrato_h` | Tipo de contrato | Contrato | categorica | sin_contrato \| indeterminado \| proyecto \| plazo_fijo | 2025 | Solo 2025. |
| `actividad_empresa_h` | Actividad de la empresa, institución o cliente | Trabajo | categorica | estudio_videojuegos \| software_servicios_informaticos \| educacion \| audiovisual \| marketing_publicidad \| otros \| esports \| medios_comunicacion \| localizacion \| vacío | 2025 | Solo 2025. Categoría cerrada declarada. |
| `origen_empresa_h` | Origen de la empresa, institución o cliente | Trabajo | categorica | nacional \| extranjero \| mixto \| publico \| vacío | 2025 | Solo 2025. 'Público' corresponde a organismo público. |
| `tipo_aporte_h` | Tipo de aporte según situación contractual | Contrato | categorica | monotributo \| autonomo \| caja_provincial \| ninguna \| vacío | 2025 | Solo 2025. |
| `aportes_jubilatorios_h` | Realiza o le realizan aportes jubilatorios | Contrato | categorica | si \| no \| vacío | 2025 | Solo 2025. |
| `horas_extras_h` | Realiza horas extras habitualmente | Trabajo | categorica | si \| no \| vacío | 2025 | Solo 2025. |
| `multiempleo` | Tiene más de un trabajo | Trabajo | booleano | true \| false | 2025 | Solo 2025. |
| `moneda` | Moneda principal del salario | Salario | categorica | ARS \| USD \| EUR \| CAD \| Cripto \| Mixto \| No cobra \| vacío | 2022a \| 2023 \| 2024 \| 2025 | 2022b queda vacío: la pregunta está codificada sin etiquetas. 2022a se asume ARS. |
| `salary_source` | Fuente del salario | Salario | categorica | 2022a_neto_mensual \| 2022a_bruto_mensual \| 2022b_hora_ars \| 2023_hora_ars \| 2024_texto \| 2025_texto | todas | Indica de qué columna y unidad se partió. Todo se convierte con dólar oficial. |
| `salary_hours_assumed` | Horas asumidas para pasar de mensual a hora | Salario | booleano | true \| false | todas | true cuando no había jornada declarada (2022a) o cuando el texto indicaba un período mensual/diario. |
| `fx_oficial` | Tipo de cambio oficial del período (ARS/USD) | Salario | numerica | ARS por USD | todas | Promedio del período de la ola, dólar oficial venta (BCRA vía argentinadatos). Se usa para todos los salarios. |
| `eur_usd` | Tipo de cambio EUR/USD del período | Salario | numerica | USD por EUR | todas | Promedio del período (BCE vía Frankfurter). Solo para salarios declarados en euros. |
| `salary_usd_hour_oficial` | Salario en USD/hora | Salario | numerica | USD/hora | todas | Calculado con dólar oficial. Puede contener outliers; usar salary_usd_hour_clean_oficial para análisis. |
| `salary_usd_hour_clean_oficial` | Salario en USD/hora limpio | Salario | numerica | USD/hora | todas | Calculado con dólar oficial; solo valores dentro del rango de la ola: 0,5-200 (2022a), 0,5-100 (2022b/2023), 0,5-300 (2024/2025). |
| `salary_flag` | Calidad del salario | Salario | categorica | ok \| missing \| no_salario \| unparseable \| outlier \| moneda_no_soportada \| crypto_sin_monto \| sin_fx | todas | No se imputan valores. Los outliers se marcan. |
| `salary_usd_hour_equipo_2025` | Salario USD/hora normalizado por el equipo (2025) | Salario | numerica | USD/hora | 2025 | Columna original 60, limpiada. Se conserva como referencia; no se usa para el cálculo. |
| `conformidad_sueldo_1_5` | Conformidad con el sueldo (1-5) | Condiciones | ordinal | 1 \| 2 \| 3 \| 4 \| 5 | todas | 1 = muy disconforme; 5 = muy conforme. En 2023 se convirtieron las etiquetas. |
| `conformidad_contratacion_1_5` | Conformidad con la condición contractual (1-5) | Condiciones | ordinal | 1 \| 2 \| 3 \| 4 \| 5 \| vacío | 2025 | Solo 2025. 1 = muy disconforme; 5 = muy conforme. |
| `equidad_salarial_h` | Percepción de equidad salarial | Condiciones | categorica | si \| no \| no_sabe \| no_aplica \| vacío | 2022b-2025 | 2022a no la pregunta. 2022b codificado 1=si, 2=no sabe, 3=no. |
| `obra_social_h` | Obra social o prepaga pagada por el empleador | Contrato | categorica | si \| parcial \| no \| no_sabe \| no_aplica \| vacío | todas | 2025 combina obra social y prepaga. |
| `conciliacion_dificil` | Le resulta difícil conciliar trabajo y vida personal | Condiciones | categorica | dificil \| no_dificil | 2025 | Solo 2025. |
| `protocolo_genero_h` | Protocolo de género | Condiciones | categorica | si \| no \| no_sabe | 2023 \| 2024 \| 2025 | No se pregunta en 2022. |
| `violencia` | Sufrió o presenció violencia laboral | Condiciones | booleano | true \| false \| vacío | todas | Derivado de la pregunta general y de los motivos. |
| `violencia_count` | Cantidad de motivos de violencia | Condiciones | numerica | 0-N | todas | Cuenta motivos seleccionados; 0 = no sufrió ni presenció. |
| `comunidad` | Forma parte de una comunidad de la industria | Comunidad | booleano | true \| false | 2025 | Solo 2025. |
| `game_jam_h` | Participación en game jams 2025 | Comunidad | categorica | no \| 1_2 \| 3_5 \| 6_mas | 2025 | Solo 2025. |
| `juegos_publicados_h` | Particip? en el desarrollo de juegos publicados | Comunidad | categorica | no \| dependencia \| independiente \| ambos | 2025 | Solo 2025. |
| `ingresos_publicacion_h` | Ingresos por publicación de videojuegos | Comunidad | categorica | no_ingresos \| no_participo \| esporadicos \| regulares | 2025 | Solo 2025. |
| `sentido_comunidad_h` | Sentido asociado a la idea de comunidad | Comunidad | categorica | apoyo \| colaboracion \| pertenencia \| redes \| aprendizaje \| critica \| ns_nc \| otro \| vacío | 2025 | Solo 2025. Categorización temática de una respuesta abierta breve; no se publica el texto original. |
| `beneficios_count` | Cantidad de beneficios laborales | Contrato | numerica | 0-N \| vacío | 2023-2025 | 2022 no permite contar beneficios de forma confiable. |
| `tiene_beneficios` | Tiene beneficios laborales | Contrato | booleano | true \| false \| vacío | todas | En 2022a surge de una pregunta sí/no; en el resto, de la lista de beneficios. |

## Variables no publicadas

Se excluyen del dataset público todos los campos de texto libre y los cuasi-identificadores:
`empresa_nombre`, `localidad`, `rol_texto`, `comentario_final`, `violencia_texto`,
`layoffs_texto`, `protocolo_texto`, `institucion_formacion`, `respuestas_originales`,
`id_respuesta`, timestamps exactos y cualquier texto abierto.

El detalle de la anonimización está en `docs/privacidad.md`.
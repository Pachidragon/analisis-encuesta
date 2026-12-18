# Crosswalk completo de columnas

Una fila por variable canónica. Entre corchetes va el índice de la columna original y el encabezado recortado. `—` significa que la ola no tiene esa variable.


## Metadata

### `timestamp` · fecha · núcleo: no
Fecha de respuesta.

- **2022a**: [0] Marca temporal
- **2022b**: [2] Marca de tiempo (dd/mm/yyyy)
- **2023**: [0] Marca temporal
- **2024**: [0] Marca temporal
- **2025**: [0] Marca temporal

### `id_respuesta` · id · núcleo: no
Solo 2022b.

- **2022b**: [0] ID de respuesta

### `estado_respuesta` · categorica · núcleo: no
Solo 2022b.

- **2022b**: [1] Estado de respuesta

### `tiempo_respuesta` · numerica · núcleo: no
Segundos; solo 2022b.

- **2022b**: [3] Tiempo necesario para completar (segundos)

### `puntuacion` · numerica · núcleo: no
Solo 2025.

- **2025**: [87] Puntuación

### `ola` · derivada · núcleo: no
Se agrega en el ETL: 2022a/2022b/2023/2024/2025.

- **Todas las olas**: derivada en el ETL (no hay una columna fuente única)


## Perfil

### `edad` · numerica/categorica · núcleo: sí
2022a no pregunta edad. Formatos y rangos pueden diferir.

- **2022b**: [4] ¿Qué edad tenés?
- **2023**: [1] A. ¿Qué edad tenés?
- **2024**: [1] A. ¿Qué edad tenés?
- **2025**: [2] 2. ¿Qué edad tenés?

### `genero` · categorica · núcleo: sí
Categorías no idénticas entre olas; homologar.

- **2022a**: [35] ¿Con qué género te identificas?
- **2022b**: [5] En relación a mi género me identifico como:Tu género es el modo en el que te percibes y d…
- **2023**: [2] B. En relación a mi género me identifico como:
- **2024**: [2] B. En relación a mi género me identifico como:
- **2025**: [3] 3. En relación a tu género te identiﬁcas como:

### `genero_otro` · texto · núcleo: no
Texto libre.

- **2022a**: [36] Si marco "otro", ¿cual?

### `pronombres` · categorica · núcleo: no
Solo 2023-2024.

- **2023**: [3] C. ¿Qué pronombres utilizas más frecuentemente?
- **2024**: [3] C. ¿Qué pronombres utilizas más frecuentemente?

### `orientacion_sexual` · categorica · núcleo: no
2025 no la pregunta.

- **2022a**: [37] Orientación Sexual
- **2022b**: [6] En cuanto a mi orientación sexual, me identifico cómo:
- **2023**: [4] D. En cuanto a mi orientación sexual me identifico como:
- **2024**: [4] D. En cuanto a mi orientación sexual me identifico como:

### `comunidad_lgtbiq` · texto · núcleo: no
Solo 2022a.

- **2022a**: [38] Si te considerás parte de la comunidad LGTBIQ ¿con cual/es comunidad/es internas te repre…

### `pais_nacimiento` · categorica · núcleo: no
Solo 2025.

- **2025**: [6] 6. ¿En qué país naciste?

### `provincia` · categorica · núcleo: sí
2022a la pregunta como '¿Desde dónde estás trabajando?'.

- **2022a**: [1] ¿Desde dónde estás trabajando?
- **2022b**: [7] Mi provincia de residencia actual es:
- **2023**: [5] E. Mi provincia de residencia actual es:
- **2024**: [5] E. Mi provincia de residencia actual es:
- **2025**: [4] 4. ¿En qué provincia / jurisdicción vivís actualmente?

### `localidad` · texto · núcleo: no
Texto libre; normalizar contra provincia.

- **2022a**: [2] ¿Nos dirías la ciudad?
- **2022b**: [8] Si deseas, podés especificar la ciudad:
- **2023**: [6] F. Si deseás podés especificar la ciudad:
- **2024**: [6] F. Si deseás podés especificar la ciudad:
- **2025**: [5] 5. Especiﬁcar localidad:

### `nivel_educativo` · categorica · núcleo: sí
Categorías y granularidad distintas.

- **2022a**: [3] Nivel de estudios alcanzado
- **2022b**: [11] Nivel de estudio máximo alcanzado hasta el momento es:(Por favor, indicá el nivel de form…
- **2023**: [7] G. Maximo nivel educativo alcanzado (completo/incompleto)
- **2024**: [7] G. ¿Cuál es tu máximo nivel educativo alcanzado?
- **2025**: [8] 8. ¿Cuál es tu máximo nivel educativo alcanzado?

### `estado_educativo` · categorica · núcleo: no
Completo/incompleto/cursando.

- **2022a**: [4] Estado
- **2022b**: [12] Estado de dicho estudio:
- **2023**: [8] H. ¿Estás actualmente cursando ese nivel educativo?
- **2024**: [8] H. ¿Cuál es el estado de tu máximo nivel educativo alcanzado?

### `finalizo_grado` · categorica · núcleo: no
Solo 2025.

- **2025**: [10] 10. ¿Finalizaste la carrera de grado?

### `personas_a_cargo` · categorica · núcleo: no
2022 no la pregunta.

- **2023**: [31] AE. ¿Tenes personas a tu cargo? Hijes, personas mayores, etc…
- **2024**: [36] AI. ¿Tenes personas a tu cargo?
- **2025**: [7] 7. ¿Tenés personas a tu cargo?


## Formación

### `formacion_vj` · categorica · núcleo: no
2025 cambia el enfoque ('¿cómo te formaste?'). 2022a/b no tienen equivalente claro.

- **2023**: [9] I. ¿Esta formación fue específica para el desarrollo de videojuegos?
- **2024**: [9] I. ¿Esta formación estuvo orientada especificamente a videojuegos?
- **2025**: [9] 9. ¿Cómo te formaste para trabajar en la industria de videojuegos?

### `tipo_formacion_vj` · multi · núcleo: no
Solo 2023-2024.

- **2023**: [10] J. ¿Qué tipo de formación tuviste EXCLUSIVAMENTE en relación al desarrollo de videojuegos?
- **2024**: [10] J. ¿Qué tipo de formación tuviste EXCLUSIVAMENTE orientada a videojuegos?

### `institucion_formacion` · texto · núcleo: no
Texto libre.

- **2022a**: [6] Universidad / Institución
- **2022b**: [13] Universidad o Institución donde realizaste dicha formación:
- **2023**: [12] L. Institución/es donde realizaste dicha formación (relacionada al área de videojuegos):
- **2024**: [12] L. Institución/es donde realizaste dicha formación (relacionada al área de videojuegos):
- **2025**: [11] 11. La institución donde te formaste es/son...

### `tipo_institucion_vj` · categorica · núcleo: no
Pública / privada / ambas.

- **2023**: [11] K. Esta/s institución/es de formación en videojuegos fue/fueron…
- **2024**: [11] K. Esta/s institución/es de formación en videojuegos fue/fueron…

### `instituciones_vj_lista` · multi · núcleo: no
Solo 2025.

- **2025**: [12] 12. En tu trayectoria formativa en VJ, ¿cursaste en alguna/s de las siguientes Institucio…

### `estado_formacion_vj` · categorica · núcleo: no
Solo 2023-2024.

- **2023**: [13] M. Estado de la formación específica en videojuegos
- **2024**: [13] M. Estado de la formación específica en videojuegos

### `carrera` · texto · núcleo: no
Solo 2022a.

- **2022a**: [5] Título o Carrera


## Trabajo

### `trabaja_industria` · categorica · núcleo: no
Solo 2024-2025.

- **2024**: [14] N. ¿Actualmente estás trabajando en la industria?
- **2025**: [1] ¿Actualmente estás trabajando en la industria?

### `relacion_trabajo` · categorica · núcleo: sí
Dependencia vs. freelance/propia actividad. 2025 la separa en una pregunta propia.

- **2022b**: [14] (Full Time) Relación de dependencia - Empresa Nacional · [15] (Part Time) Relación de dependencia - Empresa Nacional · [16] (Full Time) Relación de dependencia - Empresa en el Exterior · [17] (Part Time) Relación de dependencia - Empresa en el Exterior · [18] (Full Time) Freelance o Monotributo · [19] (Part Time) Freelance o Monotributo · [20] Pasantía (es remunerado) · [21] Práctica Profesional (no es remunerado) · [22] Otros (texto)
- **2023**: [14] N. Modalidad de Trabajo (marcar todas las que apliquen)
- **2024**: [15] Ñ. Modalidad de Trabajo
- **2025**: [15] 15. Ese trabajo lo haces...

### `jornada` · categorica · núcleo: sí
Full time / part time. 2022a la mezcla con tipo de contratación.

- **2022a**: [7] Modalidad de Trabajo (Contrato)
- **2022b**: [14] (Full Time) Relación de dependencia - Empresa Nacional · [15] (Part Time) Relación de dependencia - Empresa Nacional · [16] (Full Time) Relación de dependencia - Empresa en el Exterior · [17] (Part Time) Relación de dependencia - Empresa en el Exterior · [18] (Full Time) Freelance o Monotributo · [19] (Part Time) Freelance o Monotributo · [20] Pasantía (es remunerado) · [21] Práctica Profesional (no es remunerado) · [22] Otros (texto)
- **2023**: [14] N. Modalidad de Trabajo (marcar todas las que apliquen)
- **2024**: [15] Ñ. Modalidad de Trabajo
- **2025**: [27] 27. Tu trabajo actual es

### `modalidad_trabajo` · multi · núcleo: no
2025 no tiene pregunta equivalente; usar relacion_trabajo + jornada.

- **2022a**: [7] Modalidad de Trabajo (Contrato)
- **2022b**: [14] (Full Time) Relación de dependencia - Empresa Nacional · [15] (Part Time) Relación de dependencia - Empresa Nacional · [16] (Full Time) Relación de dependencia - Empresa en el Exterior · [17] (Part Time) Relación de dependencia - Empresa en el Exterior · [18] (Full Time) Freelance o Monotributo · [19] (Part Time) Freelance o Monotributo · [20] Pasantía (es remunerado) · [21] Práctica Profesional (no es remunerado) · [22] Otros (texto)
- **2023**: [14] N. Modalidad de Trabajo (marcar todas las que apliquen)
- **2024**: [15] Ñ. Modalidad de Trabajo

### `modalidad_principal` · categorica · núcleo: no
Solo 2024.

- **2024**: [16] O. Indicá cuál de todas es tu modalidad principal de trabajo

### `modalidad_otro` · texto · núcleo: no
Solo 2022b: texto libre de 'Otros'.

- **2022b**: [22] Otros (texto) · [24] Otro (texto)

### `presencialidad` · categorica · núcleo: sí
Remoto / híbrido / presencial. 2022a solo la insinúa en col. 7.

- **2022b**: [23] Forma de trabajo
- **2023**: [15] O. Forma de trabajo (considerando tu modalidad principal)
- **2024**: [17] P. Forma de trabajo
- **2025**: [26] 26. Tu trabajo actual lo realizas de manera...

### `cantidad_trabajos` · numerica · núcleo: no
Solo 2025.

- **2025**: [13] 13. ¿Cuántos trabajos tenés actualmente?

### `trabajos_vj` · numerica · núcleo: no
Solo 2025.

- **2025**: [14] 14. ¿Cuántos vinculados a videojuegos?

### `actividad_empresa` · categorica · núcleo: no
Categorías distintas; 2025 es texto/categoría más amplia.

- **2022a**: [30] Actividad Principal
- **2025**: [16] 16. ¿Cuál es la actividad de la empresa para la que trabajás exactamente? (¿A qué se dedi…

### `origen_empresa` · categorica · núcleo: no
Solo 2025.

- **2025**: [17] 17. ¿De qué origen es la empresa/institución/negocio o cliente principal para el que trab…

### `tamano_empresa` · categorica · núcleo: no
Rangos distintos.

- **2022a**: [29] Cantidad de personas en tu "empresa" de trabajo
- **2025**: [18] 18. Aproximadamente, ¿cuántas personas incluyéndote a vos trabajan en dicha empresa/insti…

### `forma_juridica` · categorica · núcleo: no
Solo 2025.

- **2025**: [19] 19. ¿Qué forma jurídica tiene la empresa/institución/negocio para la que trabajas?

### `area_principal` · categorica · núcleo: sí
2022a/b no tienen área cerrada: se deriva de rol_texto o areas_todas.

- **2023**: [19] S. ¿Cuál es el área de trabajo PRINCIPAL en la que te desempeñas actualmente? (una sola o…
- **2024**: [22] U. ¿Cuál es el área de trabajo PRINCIPAL en la que te desempeñas actualmente?
- **2025**: [21] 21. ¿Cuál es el área de trabajo PRINCIPAL en la que te desempeñas actualmente?

### `areas_todas` · multi · núcleo: sí
Multiselección. 2022b son dummies con '1'; 2023/2024 una celda con varios valores; 2025 dummies.

- **2022b**: [31] Artes gráficas · [32] Letras · [33] Management · [34] Desarrollo · [35] QA · [36] Sonido · [37] Enseñanza · [38] Esports · [39] Streaming / Creación de Contenido · [40] RRHH · [41] Marketing · [42] Otro (texto)
- **2023**: [20] T. ¿Cuáles son TODAS las Áreas de trabajo en las que te desempeñas actualmente? (respuest…
- **2024**: [21] T. ¿Cuáles son TODAS las Áreas de trabajo en las que te desempeñas actualmente?
- **2025**: [20] 20. ¿Cuáles son TODAS las Áreas de trabajo en las que te desempeñas actualmente?

### `rol_texto` · texto · núcleo: no
Puesto/rol declarado. Se puede categorizar a áreas con NLP o reglas.

- **2022a**: [19] ¿Cuál es el título de área que mejor describe tu tarea?
- **2022b**: [43] En este campo podés especificar tu puesto/rol:

### `rol_otro` · texto · núcleo: no
Solo 2022a: texto libre cuando el rol no estaba en la lista.

- **2022a**: [20] Si pusiste "otro" ¿que rol es?

### `seniority` · categorica · núcleo: sí
2022b viene codificado 1-10 sin etiquetas.

- **2022a**: [21] Señority (Nivel de experiencia)
- **2022b**: [44] ¿Cuál es tu "nivel" de trabajo en tu puesto actual?
- **2023**: [21] U. ¿Cuál es tu "nivel" de trabajo en tu puesto actual?
- **2024**: [23] V. ¿Cuál es tu nivel de experiencia laboral en tu puesto principal?
- **2025**: [22] 22. ¿Cuál es tu nivel de experiencia laboral en tu puesto principal?

### `seniority_otro` · texto · núcleo: no
Texto libre.

- **2022a**: [22] Si seleccionó "Otro" en Seniority, por favor escriba el nombre del seniority de su puesto.
- **2022b**: [45] Otro (texto)

### `anios_experiencia` · numerica · núcleo: sí
Numérico; revisar ceros y valores extremos.

- **2022a**: [23] Años de experiencia en este rol...
- **2022b**: [46] ¿Cuántos años de experiencia tenés en el área en el que te desarrollas?(Si llevas menos d…
- **2023**: [22] V. ¿Cuántos años de experiencia tenés en el área en el que te desarrollas? (en números)
- **2024**: [24] W. ¿Cuántos años de experiencia tenés en el área en el que te desarrollas? (en números)
- **2025**: [24] 24. ¿Cuántos años de experiencia tenés en el área en el que te desarrollas?

### `anios_empresa` · numerica · núcleo: no
Solo 2022a.

- **2022a**: [24] Años en la empresa actual...

### `anios_rol` · numerica · núcleo: no
Solo 2022a.

- **2022a**: [25] Años en el rol actual (título de área)...

### `antiguedad_industria` · numerica · núcleo: no
Solo 2024-2025.

- **2024**: [25] X. ¿Cuántos años de antigüedad total tenés en la industria de videojuegos, sin importar e…
- **2025**: [25] 25. ¿Cuántos años de antigüedad total tenés en la industria de videojuegos, sin importar …

### `liderazgo` · categorica · núcleo: no
Solo 2025: ¿el puesto implica liderazgo?

- **2025**: [23] 23. Tu puesto actual ¿implica responsabilidades de liderazgo o dirección sobre un equipo …


## Clima

### `liderazgo_genero` · categorica · núcleo: no
Quién ocupa los puestos de liderazgo. 2022b codificado.

- **2022b**: [58] Los puestos liderazgo en tu empresa/cliente/contratista estan a cargo de:
- **2023**: [40] AN. Los puestos liderazgo en tu empresa/cliente/contratista están a cargo, en su mayoría …
- **2024**: [44] AP. Los puestos de liderazgo de la IECC están, en su mayoría (50% o más), a cargo de:
- **2025**: [66] 45. Los puestos de liderazgo de la empresa/institución/negocio están, en su mayoría a car…

### `liderazgo_otro` · texto · núcleo: no
Solo 2022b.

- **2022b**: [59] Otro (texto)

### `jefe_genero` · categorica · núcleo: no
Solo 2025.

- **2025**: [65] 44. ¿Es tu jefe directo una mujer o un varón?

### `pares_genero` · categorica · núcleo: no
Solo 2025.

- **2025**: [67] 46. En tu lugar de trabajo, quienes tienen el mismo cargo/puesto que vos son:

### `identidad_genero_influye` · categorica · núcleo: no
Solo 2025.

- **2025**: [68] 47. Crees que tu identidad de género influye:


## Contrato y salario

### `tipo_contrato` · categorica · núcleo: no
Solo 2025: indeterminado, plazo fijo, proyecto, sin contrato.

- **2025**: [29] 29. ¿Qué tipo de contrato firmaste por tu trabajo principal vinculado a videojuegos?

### `situacion_registro` · categorica · núcleo: sí
Preguntas distintas (en blanco/negro, deducción, registrado, aportes). No equivalen 1:1.

- **2022a**: [8] La modalidad de trabajo la percibe:
- **2022b**: [29] Tu salario lo percibís:
- **2023**: [18] R. Tu salario ¿lo percibís con deducción impositiva? (te descuentan impuestos, obra socia…
- **2024**: [20] S. ¿Tu trabajo se encuentra registrado?
- **2025**: [30] 30. Por ese trabajo principal vinculado a videojuegos, ¿realizas o te realizan aportes ju…

### `aportes_jubilatorios` · categorica · núcleo: no
Solo 2025.

- **2025**: [30] 30. Por ese trabajo principal vinculado a videojuegos, ¿realizas o te realizan aportes ju…

### `pagos_legales` · multi · núcleo: no
Monotributo, autónomo, caja provincial, ninguno. Solo 2025.

- **2025**: [31] 31. Por ese trabajo pagás...

### `deduccion_impositiva` · categorica · núcleo: no
Solo 2023.

- **2023**: [18] R. Tu salario ¿lo percibís con deducción impositiva? (te descuentan impuestos, obra socia…

### `salario_bruto_mensual_ars` · numerica · núcleo: no
Mensual bruto en ARS. 2022b también tiene hora neta.

- **2022a**: [9] Salario mensual o retiro BRUTO (en Pesos Argentinos)
- **2022b**: [26] ¿Cuál es tu salario bruto mensual en pesos Argentinos?Si cobrás en otra moneda por favor …

### `salario_neto_mensual_ars` · numerica · núcleo: no
Solo 2022a.

- **2022a**: [10] Salario mensual o retiro NETO

### `salario_hora_ars` · numerica · núcleo: no
Hora neta en ARS.

- **2022b**: [25] ¿Cuál es tu sueldo neto en pesos argentinos por hora?Sueldo neto es aquel que se percibe …
- **2023**: [16] P. ¿Cuál es tu sueldo neto en pesos argentinos por hora?

### `salario_hora_texto` · texto · núcleo: no
Texto libre con moneda y monto; hay que parsear.

- **2024**: [19] R. ¿Cuál es tu sueldo neto por hora? Indicá moneda/s y monto por hora.
- **2025**: [59] 39. ¿Cuál es tu sueldo en mano por hora o valor por hora de trabajo? Indicá moneda/s y mo…

### `salario_hora_usd` · numerica · núcleo: no
Columna ya normalizada por el equipo, pero contiene #N/A, #REF! y formatos 'usd10,00'. No confiar sin limpiar. Para el resto de olas hay que derivarla.

- **2025**: [60] Normalizada columna por hora USD x HORA

### `salario_hora_usd_derivado` · derivada · núcleo: sí
Indicador clave para comparar olas. Se construye en el ETL: ARS nominal -> USD con tipo de cambio documentado por ola; 2025:60 sirve de referencia pero requiere limpieza.

- **Todas las olas**: derivada en el ETL (no hay una columna fuente única)

### `moneda` · categorica · núcleo: sí
2022a pregunta 'cobro en dólares', no moneda principal.

- **2022a**: [11] Cobro en dólares
- **2022b**: [27] ¿Cuál es la principal moneda en la que percibís tu salario?Si cobras en una combinación d…
- **2023**: [17] Q. ¿Cuál es la principal moneda en la que percibís tu salario?
- **2024**: [18] Q. ¿Cuál es la principal moneda en la que percibís tu salario?
- **2025**: [57] 38. ¿En qué moneda/s cobras por tu trabajo?

### `moneda_otro` · texto · núcleo: no
Solo 2022b: combinaciones u 'otra' moneda.

- **2022b**: [28] Otra / combinación de moneda (texto)

### `salario_registro_otro` · texto · núcleo: no
Solo 2022b.

- **2022b**: [30] Otro (texto)

### `cobro_dolares` · categorica · núcleo: no
Solo 2022a.

- **2022a**: [11] Cobro en dólares

### `tipo_cambio` · numerica · núcleo: no
Solo 2022a; valor de dólar declarado.

- **2022a**: [12] ¿Cuál fue el último valor de dólar que tomaron?

### `ajuste_inflacion` · categorica · núcleo: no
Solo 2022a.

- **2022a**: [15] ¿Tuviste Ajustes por inflación durante el 2021?

### `porcentaje_ajuste` · numerica · núcleo: no
Solo 2022a.

- **2022a**: [16] ¿De qué % fue el ajuste total?

### `partes_ajuste` · categorica · núcleo: no
Solo 2022a.

- **2022a**: [17] ¿Los aumentos o ajustes los recibiste en partes o completos?

### `cantidad_partes_ajuste` · numerica · núcleo: no
Solo 2022a.

- **2022a**: [18] Si aplica, ¿en cuantas partes?

### `bono` · categorica · núcleo: no
Solo 2022a.

- **2022a**: [14] ¿Recibís algún tipo de Bono?

### `beneficios` · multi · núcleo: sí
2022a/b son texto o sí/no; 2023/2024 una celda multivalor; 2025 dummies por beneficio.

- **2022a**: [31] ¿Tiene beneficios? · [32] ¿Podrías describir los mejores beneficios que tengas?
- **2022b**: [50] En caso de tener beneficios o bonos adicionales al salario, por favor contanos brevemente…
- **2023**: [30] AD. ¿contás o contaste, en los últimos 6 meses, con alguno/s de los siguientes beneficios…
- **2024**: [30] AC. ¿Contás o contaste con alguno de los siguientes beneficios por parte de tu IECC?
- **2025**: [32] 32. Por ese trabajo, tenés... [Aguinaldo] · [33] 32. Por ese trabajo, tenés... [Obra social] · [34] 32. Por ese trabajo, tenés... [Aseguradora de Riesgos del Trabajo (ART)] · [35] 32. Por ese trabajo, tenés... [Vacaciones pagas] · [36] 32. Por ese trabajo, tenés... [Horas extras pagas] · [37] 32. Por ese trabajo, tenés... [Feriados o días de descanso] · [38] 32. Por ese trabajo, tenés... [Días pagos por enfermedad] · [39] 32. Por ese trabajo, tenés... [Licencia paga por maternidad /paternidad] · [40] 32. Por ese trabajo, tenés... [Días pagos por estudio] · [41] 32. Por ese trabajo, tenés... [Licencias por enfermedad de personas a cargo] · [42] 32. Por ese trabajo, tenés... [Licencia por adopción] · [43] 32. Por ese trabajo, tenés... [Asignaciones familiares] · [44] 32. Por ese trabajo, tenés... [Guardería / compensación afín] · [45] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Capacitaciones pagas… · [46] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Bonos adicionales al… · [47] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Descuentos en servic… · [48] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Día de cumpleaños li… · [49] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Cobertura o boniﬁcac… · [50] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Cobertura o boniﬁcac… · [51] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Cobertura o boniﬁcac… · [52] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Prepaga] · [53] 34. ¿Hay algún otro beneficio o bonificación que recibas por tu trabajo principal en la i…

### `obra_social` · categorica · núcleo: sí
2025 separa obra social y prepaga.

- **2022a**: [33] ¿La empresa te paga prepaga u obra social?
- **2022b**: [48] La empresa/cliente/contratista para quien trabajás ¿paga tu obra social?
- **2023**: [26] Z. La empresa/cliente/contratista para quién trabajás ¿paga tu obra social?
- **2024**: [26] Y. La IECC ¿paga tu obra social o prepaga?
- **2025**: [33] 32. Por ese trabajo, tenés... [Obra social] · [52] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Prepaga]

### `obra_social_otro` · texto · núcleo: no
Solo 2022b.

- **2022b**: [49] Otro (texto)

### `vacaciones_pagas` · categorica · núcleo: no
Solo 2024-2025.

- **2024**: [28] AA. ¿Tenés vacaciones pagas?
- **2025**: [35] 32. Por ese trabajo, tenés... [Vacaciones pagas]

### `licencias_estudio` · categorica · núcleo: no
Solo 2023-2025.

- **2023**: [27] AA. La empresa/cliente/contratista para quién trabajás ¿respeta las licencias por días de…
- **2024**: [27] Z. La IECC ¿respeta las licencias por días de estudio y/o examen?
- **2025**: [40] 32. Por ese trabajo, tenés... [Días pagos por estudio]

### `licencias_personales` · categorica · núcleo: no
Solo 2024.

- **2024**: [29] AB. La IECC ¿contempla licencias por motivos personales?

### `licencia_enfermedad_cargo` · categorica · núcleo: no
Solo 2023-2025.

- **2023**: [32] AF. Tu empresa o empleadores ¿contemplan licencia por enfermedad de las personas a cargo …
- **2024**: [37] AJ. La IECC ¿contempla licencia por enfermedad de las personas a cargo tuyo?
- **2025**: [41] 32. Por ese trabajo, tenés... [Licencias por enfermedad de personas a cargo]

### `licencia_adopcion` · categorica · núcleo: no
Solo 2023-2025.

- **2023**: [33] AG. Tu empresa o empleadores ¿respetan las licencias por adopción y nacimiento?
- **2024**: [38] AK. La IECC ¿respeta las licencias por adopción y nacimiento?
- **2025**: [42] 32. Por ese trabajo, tenés... [Licencia por adopción]

### `asignaciones_familiares` · categorica · núcleo: no
Solo 2023-2025.

- **2023**: [34] AH. ¿Recibís asignaciones familiares por las personas que tenés a tu cargo?
- **2024**: [39] AL. ¿Recibís asignaciones familiares por las personas que tenés a tu cargo?
- **2025**: [43] 32. Por ese trabajo, tenés... [Asignaciones familiares]

### `guarderia` · categorica · núcleo: no
Solo 2023-2025.

- **2023**: [35] AI. Tu empresa o empleadores ¿cuenta con guardería o compensación afin?
- **2024**: [40] AM. La IECC ¿cuenta con guardería o compensación afín?
- **2025**: [44] 32. Por ese trabajo, tenés... [Guardería / compensación afín]

### `aguinaldo` · categorica · núcleo: no
Solo 2025.

- **2025**: [32] 32. Por ese trabajo, tenés... [Aguinaldo]

### `art` · categorica · núcleo: no
Solo 2025.

- **2025**: [34] 32. Por ese trabajo, tenés... [Aseguradora de Riesgos del Trabajo (ART)]

### `feriados` · categorica · núcleo: no
Solo 2025.

- **2025**: [37] 32. Por ese trabajo, tenés... [Feriados o días de descanso]

### `enfermedad_paga` · categorica · núcleo: no
Solo 2025.

- **2025**: [38] 32. Por ese trabajo, tenés... [Días pagos por enfermedad]

### `maternidad_paternidad` · categorica · núcleo: no
Solo 2025.

- **2025**: [39] 32. Por ese trabajo, tenés... [Licencia paga por maternidad /paternidad]

### `horas_extras` · categorica · núcleo: no
Solo 2025: realiza y si le pagan.

- **2025**: [28] 28. Habitualmente, ¿realizás horas extras? · [36] 32. Por ese trabajo, tenés... [Horas extras pagas]

### `capacitaciones` · categorica · núcleo: no
Solo 2025.

- **2025**: [45] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Capacitaciones pagas…

### `bonos_beneficio` · categorica · núcleo: no
Solo 2025.

- **2025**: [46] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Bonos adicionales al…

### `descuentos` · categorica · núcleo: no
Solo 2025.

- **2025**: [47] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Descuentos en servic…

### `cumpleanos_libre` · categorica · núcleo: no
Solo 2025.

- **2025**: [48] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Día de cumpleaños li…

### `internet` · categorica · núcleo: no
Solo 2025.

- **2025**: [49] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Cobertura o boniﬁcac…

### `insumos` · categorica · núcleo: no
Solo 2025.

- **2025**: [50] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Cobertura o boniﬁcac…

### `software` · categorica · núcleo: no
Solo 2025.

- **2025**: [51] 33. Por ese trabajo ¿contás con alguno de los siguientes beneﬁcios? [Cobertura o boniﬁcac…

### `subsidio_beca` · categorica · núcleo: no
Solo 2025.

- **2025**: [55] 36. ¿Percibís algún subsidio o beca para el desarrollo de videojuegos?


## Clima

### `conformidad_sueldo` · ordinal · núcleo: sí
Escalas no idénticas: revisar 1-5 vs categorías.

- **2022a**: [13] ¿Qué tan conforme estas con tu sueldo?
- **2022b**: [47] ¿Cuál indicarías que es tu nivel de conformidad con tu sueldo actual?
- **2023**: [24] X. ¿Cuál dirías que es tu nivel de conformidad con tu sueldo actual?
- **2024**: [32] AE. ¿Cuál dirías que es tu nivel de conformidad con tu sueldo actual?
- **2025**: [61] 40. ¿Cuál dirías que es tu nivel de conformidad con tu sueldo actual?

### `conformidad_contratacion` · ordinal · núcleo: no
Solo 2023-2025.

- **2023**: [23] W. ¿Cuál dirías que es tu nivel de conformidad con tu condición de contratación actual?
- **2024**: [31] AD. ¿Cuál dirías que es tu nivel de conformidad con tu condición de contratación actual?
- **2025**: [54] 35. ¿Cuál dirías que es tu nivel de conformidad con tu condición de contratación actual?

### `reconocimiento_creditos` · ordinal · núcleo: no
2022a no la pregunta.

- **2022b**: [71] ¿Que tan seguido considerás que tu trabajo es debidamente reconocido en los créditos de l…
- **2023**: [25] Y. ¿Qué tan seguido considerás que tu trabajo es debidamente reconocido en los créditos d…
- **2024**: [33] AF. ¿Qué tan seguido considerás que tu trabajo es debidamente reconocido en los créditos …
- **2025**: [63] 42. ¿Qué tan seguido considerás que tu trabajo es debidamente reconocido en los créditos …

### `equidad_salarial` · categorica · núcleo: sí
2022b codificado 1-3 sin etiquetas.

- **2022b**: [53] En cuestiones de igualdad de género en torno a los salarios, dirías que la empresa/client…
- **2023**: [38] AL. En cuestiones de igualdad de género en torno a los salarios, dirías que la empresa/cl…
- **2024**: [42] AÑ. Respecto a cuestiones de igualdad de género en torno a los salarios, dirías que la IE…
- **2025**: [56] 37. Respecto a los salarios, ¿dirías que la empresa/institución/negocio respeta la equida…

### `equidad_otro` · texto · núcleo: no
Solo 2022b.

- **2022b**: [54] Otro (texto)

### `diversidad_inclusion` · categorica · núcleo: no
2023 tiene la pregunta duplicada (39 y 46). 2022b codificado 1-2.

- **2022b**: [55] ¿Considerás que la empresa/cliente/contratista para la que trabajas busca contratar más p…
- **2023**: [39] AM. ¿Considerás que la empresa/cliente/contratista para la que trabajás tiene en cuenta l… · [46] AS. ¿Considerás que la empresa/cliente/contratista para la que trabajás tiene en cuenta l…
- **2024**: [43] AO. ¿Considerás que la IECC tiene en cuenta la diversidad e inclusión de género en el equ…

### `compromiso_diversidad` · ordinal · núcleo: no
Escalas distintas (2022a 1-10; 2022b 1-5; 2024 categórica).

- **2022a**: [34] ¿Cuál es el compromiso que tiene tu empresa con la diversidad, la equidad y la inclusión?
- **2022b**: [70] ¿Cuál es el compromiso que considerás tiene tu empresa con la diversidad, la equidad y la…
- **2024**: [50] AV. ¿Considerás que hay un compromiso explícito en la IECC para con la diversidad y la in…

### `protocolo_genero` · categorica · núcleo: no
Solo 2023-2025.

- **2023**: [44] AQ. ¿Tu empresa/cliente/contratista tiene protocolo de género?
- **2024**: [48] AT. ¿La IECC tiene protocolo de género?
- **2025**: [78] 51. ¿La empresa/institución/negocio en la que trabajas tiene protocolo de género?

### `protocolo_texto` · texto · núcleo: no
Solo 2023-2024.

- **2023**: [45] AR. Si respondiste que si, por favor describí brevemente en qué consiste y tu percepción …
- **2024**: [49] AU. Si respondiste que sí, por favor describí brevemente en qué consiste y tu percepción …

### `acciones_diversidad` · multi · núcleo: no
Solo 2025.

- **2025**: [79] 52. Se realizaron en la empresa en la que trabajas alguna de las siguientes acciones en l…

### `layoffs_afectado` · categorica · núcleo: no
Solo 2023-2024.

- **2023**: [28] AB. En el último año hubo un aumento sostenido de desvinculaciones en empresas relacionad…
- **2024**: [34] AG. En el último año hubo un aumento sostenido de desvinculaciones en empresas relacionad…

### `layoffs_texto` · texto · núcleo: no
Solo 2023-2024.

- **2023**: [29] AC. En el caso que tu situación laboral se haya visto afectada, por favor contanos tu exp…
- **2024**: [35] AH. En el caso que tu situación contractual se haya visto afectada, por favor contanos tu…

### `violencia` · multi · núcleo: sí
2022a celda con valores separados por coma; 2022b dummies; 2023 multi; 2024 solo sí/no; 2025 general + 7 dummies.

- **2022a**: [39] Sufriste o presenciaste situaciones de violencia y/o acoso por motivo de...
- **2022b**: [61] No sufrí ni presencié · [62] Diferencia de jerarquía · [63] Expresión de género · [64] Género · [65] Discapacidad · [66] Etnia · [67] Orientación sexual · [68] Otro (texto)
- **2023**: [41] AÑ. ¿Sufriste o presenciaste situaciones de violencia laboral (agresión física, acoso sex…
- **2024**: [45] AQ. En tu experiencia trabajando en videojuegos, ¿sufriste o presenciaste situaciones de …
- **2025**: [69] 48. En tu experiencia trabajando en videojuegos, ¿sufriste o presenciaste situaciones de … · [70] En tu puesto de trabajo actual, en el último año, ¿sufriste o presenciaste ... [situacion… · [71] En tu puesto de trabajo actual, en el último año, ¿sufriste o presenciaste ... [situacion… · [72] En tu puesto de trabajo actual, en el último año, ¿sufriste o presenciaste ... [situacion… · [73] En tu puesto de trabajo actual, en el último año, ¿sufriste o presenciaste ... [situacion… · [74] En tu puesto de trabajo actual, en el último año, ¿sufriste o presenciaste ... [amenazas … · [75] En tu puesto de trabajo actual, en el último año, ¿sufriste o presenciaste ... [situacion… · [76] En tu puesto de trabajo actual, en el último año, ¿sufriste o presenciaste ... [situacion…

### `violencia_medida` · categorica · núcleo: no
2022b es texto libre; el resto categoría.

- **2022b**: [69] En caso de haber respondido que si a haber sufrido o presenciado situaciones de acoso o v…
- **2023**: [42] AO. En caso de haber sufrido o presenciado situaciones de violencia laboral, ¿la empresa …
- **2024**: [46] AR. En caso de haber sufrido o presenciado situaciones de violencia laboral, ¿La IECC par…
- **2025**: [77] 50. En caso de haber sufrido o presenciado situaciones de violencia laboral, ¿La empresa/…

### `violencia_texto` · texto · núcleo: no
Texto libre.

- **2022a**: [48] Si pusiste "Otro" podes indicar cual a continuación...
- **2023**: [43] AP. En caso de haber respondido que la empresa sí tomó alguna medida al respecto, podés d…
- **2024**: [47] AS. Si respondiste que sí, favor describí brevemente cuál fue:

### `violencia_otro` · texto · núcleo: no
Solo 2022b.

- **2022b**: [68] Otro (texto)

### `temas_maltrato` · texto · núcleo: no
Solo 2022a: 3 temas frecuentes.

- **2022a**: [40] ¿Cuál considerás los 3 temas más frecuentes que te encontrás (de maltrato/abuso o discrim…

### `discapacidad` · categorica · núcleo: no
Solo 2022. 2025 solo pregunta discriminación por discapacidad (col. 73).

- **2022a**: [41] ¿Tenés alguna discapacidad o condición que debería tenerse en cuenta para optimizar tu vi…
- **2022b**: [56] ¿Tenés alguna discapacidad o condición que debería tenerse en cuenta para optimizar tu de…

### `discapacidad_texto` · texto · núcleo: no
Solo 2022a.

- **2022a**: [42] Si marcó "si" por favor describa cual/es · [44] Si marcó "si" por favor describa cual/es

### `ayuda_discapacidad` · categorica · núcleo: no
Solo 2022a.

- **2022a**: [43] Si describió alguna condición, ¿Recibe alguna ayuda / beneficio de la empresa donde traba…

### `accesibilidad` · categorica · núcleo: no
Solo 2022b.

- **2022b**: [57] Si respondiste SI a la pregunta anterior, ¿tu empresa/cliente/contratista cuenta con faci…

### `prejuicios` · categorica · núcleo: no
Solo 2022a.

- **2022a**: [45] ¿Sentís que durante este año los prejuicios culturales/sociales sobre tu orientación, gén…

### `conciliacion` · categorica · núcleo: no
Solo 2025.

- **2025**: [64] 43. ¿Te resulta difícil conciliar tus responsabilidades laborales con tu vida personal y …

### `cuidado_oportunidades` · categorica · núcleo: no
Solo 2023-2025.

- **2023**: [36] AJ. Por priorizar o hacerte cargo de las tareas de cuidado ¿tuviste que rechazar oportuni…
- **2024**: [41] AN. Por priorizar o hacerte cargo de las tareas de cuidado ¿tuviste que rechazar oportuni…
- **2025**: [62] 41. Por priorizar o hacerte cargo de las tareas de cuidado ¿tuviste que rechazar oportuni…

### `comunidad` · categorica · núcleo: no
Solo 2025.

- **2025**: [80] 53. ¿Formás parte de alguna comunidad dentro de la industria? · [81] 54. ¿De cuál comunidad formás parte?

### `comunidad_palabra` · texto · núcleo: no
Solo 2025.

- **2025**: [82] 55. En una palabra, ¿qué asocias a la idea de “comunidad” en la industria?

### `game_jam` · categorica · núcleo: no
Solo 2025.

- **2025**: [83] 56. Durante 2025, ¿participaste en alguna game jam?

### `juegos_publicados` · categorica · núcleo: no
Solo 2025.

- **2025**: [84] 57. ¿Participaste en el desarrollo de videojuegos publicados?

### `ingresos_publicacion` · categorica · núcleo: no
Solo 2025.

- **2025**: [85] 58. ¿Obtuviste algún tipo de ingreso o ganancia económica relacionada con la publicación …


## Texto

### `comentario_final` · texto · núcleo: no
Texto libre; no usar para gráficos sin clasificar.

- **2022a**: [46] Por último, ¿quieres contarnos algo más o dejarnos un comentario? ¿Cree que falta algo im…
- **2022b**: [73] ¡Gracias por participar! Tu respuesta ayuda a que logremos tener datos más claros sobre l…
- **2023**: [47] A continuación podés dejarnos cualquier sugerencia o comentario que consideres que deberí…
- **2024**: [51] A continuación podés dejarnos cualquier sugerencia o comentario que consideres que deberí…
- **2025**: [86] A continuación podés dejarnos cualquier sugerencia o comentario que consideres que deberí…

### `empresa_nombre` · texto · núcleo: no
Solo 2022a; dato sensible.

- **2022a**: [27] Nombre de la Empresa/Organización (Opcional)

### `plataformas` · multi · núcleo: no
Solo 2022a.

- **2022a**: [26] Plataformas de videojuegos en las que trabajaste este año

### `plataformas_otro` · texto · núcleo: no
Solo 2022a: plataformas no listadas.

- **2022a**: [47] Si marcaste "Otro" especifica cual/es

### `califico_empresa` · categorica · núcleo: no
Solo 2022a; dos preguntas parecidas.

- **2022a**: [28] ¿Calificaste a tu empresa en https://openqube.io y/o en https://www.glassdoor.com.ar ? · [50] ¿Calificaste a tu empresa en https://www.glassdoor.com.ar ?

### `recomendacion` · texto · núcleo: no
Solo 2023.

- **2023**: [37] AK. ¿Alguna recomendación o punto que quieras destacar?

### `respuestas_originales` · texto · núcleo: no
Solo 2025.

- **2025**: [58] Respuestas originales

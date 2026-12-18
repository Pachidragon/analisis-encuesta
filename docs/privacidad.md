# Privacidad y anonimización

## Punto de partida

La encuesta se aplicó de forma anónima: no pide nombre, email ni teléfono. El proyecto publica resultados de forma abierta. Eso da una base razonable para publicar microdatos, pero **anonimato no es lo mismo que consentimiento explícito para redistribuir cada fila**. Por eso se aplica una política conservadora.

## Qué se publica

- Variables cerradas y homologadas: edad, género, provincia, educación, trabajo, salario y condiciones de trabajo.
- `resp_id` consecutivo por ola (`2022a-0001`, etc.).
- Tabla larga de áreas, motivos de violencia, beneficios, vías de aprendizaje y acciones de género.
- Listado agregado de instituciones de formación 2025 (`data/instituciones_formacion_2025.csv`): solo nombre de institución y cantidad de menciones, sin `resp_id` ni cruces con otras variables.
- Categorías temáticas de la respuesta abierta breve sobre comunidad (`sentido_comunidad_h`): no se publica el texto original.
- Agregados y reporte de calidad.

## Qué se remueve

- Nombre de empresa u organización.
- Localidad.
- Rol o puesto en texto libre.
- Comentarios finales y cualquier respuesta abierta (incluido el texto original de “comunidad”; solo se publica su categoría temática agregada).
- Textos de violencia, layoffs y protocolos.
- Institución de formación por respuesta (solo se publica el listado agregado 2025, sin vínculo a `resp_id`).
- ID original del formulario.
- Timestamps exactos (solo se conserva la ola).
- Cualquier campo que permita reconstruir la identidad de una persona.

## Riesgo residual

Aunque no haya identificadores directos, la combinación de edad, provincia, área, seniority y empresa (si se publicara) podría reidentificar a alguien en una industria chica. Por eso:

- no se publica empresa ni localidad;
- no se publica rol en texto;
- no se publican fechas exactas;
- en el Explorador de variables se muestra la tabla completa, incluidas las celdas con 1 a 4 casos: por decisión del proyecto se prioriza la transparencia y esas celdas se marcan en gris tenue y con asterisco;
- el explorador no publica `resp_id`, salario puntual ni texto libre, y sus cruces usan variables homologadas;
- una celda chica señala un caso posible pero no identifica a una persona por sí sola; el riesgo residual se asume y se documenta en [`decisiones.md`](decisiones.md).

## `resp_id`

Es un consecutivo por ola, generado por orden de fila. No es reversible y no se corresponde con el ID original del formulario.

## Contacto

Si encontrás un dato que podría identificar a una persona, abrí un issue en el repositorio o escribí al maintainer. El dato se revisa y, si corresponde, se remueve en la siguiente versión.

## Compromiso

- Los CSV crudos no se publican.
- El dataset público se regenera desde el ETL con la lista de columnas permitidas.
- Los tests de privacidad fallan si aparece una columna prohibida o un email.

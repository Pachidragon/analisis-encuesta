# Proceso del proyecto

Bitácora de lo que pasó y por qué. Las decisiones cerradas están en [`decisiones.md`](decisiones.md).

## 2026-12-04 — Mapeo inicial

- Se revisaron los cinco CSV de `bases de datos/`.
- Se armó `mapeo/build_crosswalk.py` y el crosswalk de 136 variables canónicas.
- Se identificaron los problemas estructurales: 2022b codificada, salarios heterogéneos, denominadores distintos, 2022a sin edad.
- El crosswalk quedó como documentación, no como dataset.

## 2026-12-10 — Revisión y cambio de alcance

- Se revisó el estado: solo había mapeo, ningún dataset ni salida analítica.
- Se detectó que el crosswalk daba una falsa sensación de comparabilidad (100% de columnas asignadas no significa variables comparables).
- Se definió el objetivo real: **dataset público, anónimo y documentado**.
- Se acordó salario en **USD/hora con dos cotizaciones: oficial y MEP**.
- Se decidió incluir las cinco olas con flags de calidad.
- Se acordó licencia **CC BY 4.0** para datos y **MIT** para código.
- Se definió publicación en **GitHub Pages** bajo la cuenta `Pachidragon`, repo `analisis-encuesta`.
- Se decidió hacer primero una etapa local de pruebas y recién después subir a GitHub.

## 2026-12-10 — Construcción v0.1.0

- Se creó el ETL (`etl/`) con lectura directa de los CSV crudos.
- Se normalizaron perfil, trabajo, salario, clima y multiselección.
- Se descargaron tipos de cambio diarios y se calculó el promedio del período real de cada ola.
- Se generó:
  - `data/encuesta_wigar_wide.csv` (1.828 filas, 41 columnas en v0.1; 51 en v0.2),
  - `data/encuesta_wigar_multiselect.csv` (7.510 filas),
  - `data/diccionario.csv`, `data/schema.json`, `data/provenance.json`,
  - `qa/reporte_calidad.md`,
  - `docs/codebook.md`.
- Se agregaron tests de salario, homologaciones, esquema y privacidad.
- Se generó el sitio estático en `docs/`.

## 2026-12-10 — Reorganización del sitio

- El sitio pasó de una página a dos:
  - **Tablero** (`index.html`): salario mediano con toggle oficial/MEP y área principal.
  - **Datasets** (`datasets.html`): hero, badges, botones, tarjetas, descargas, respuestas por ola, género homologado, cobertura salarial y tipos de cambio.
- “Antes de usar los datos” y “Cómo citar” se movieron a Datasets.
- El gráfico de género pasó a barras horizontales.
- El gráfico de área principal tiene un selector deslizable al pie del gráfico: Total / 2023 / 2024 / 2025, con 2025 por defecto.
- El **Tablero** excluye 2022a de los visores generales por n=54. **Datasets** lo conserva y explica el motivo.
- El toggle oficial/MEP es estático: dos SVG pre-renderizados y un script sin dependencias.
- Se agregó `tests/test_site.py`.

## 2026-12-10 — v0.2.0: variables nuevas y navegación guiada

- Se agregaron 10 variables al dataset: liderazgo, liderazgo por género, tipo de contrato, multiempleo, conciliación, protocolo de género, comunidad, game jams, juegos publicados e ingresos por publicación.
- Se corrigió el bug de `situacion_registro_h` en 2024: 135 respuestas “NO, No tengo trabajo registrado” se clasificaban como registradas.
- El Tablero pasó a una navegación por 7 accesos: 5 temas + Síntesis + Quiero verlo todo.
- **Calidad del dato** se movió a Datasets, con su propio selector 2022b-2025.
- Selector global sticky arriba de todo (año 2023-2025 y Oficial/MEP), con 2025 por defecto. Aplica a todos los gráficos del Tablero.
- Los gráficos de serie muestran todas las olas y resaltan el año elegido.
- Se agregó la introducción con objetivo, anonimato y enlace a la página de informes.
- Se aplicó la estética del informe: fondo violeta oscuro, acentos lima y magenta, tipografía Montserrat y título con "Argentina" resaltada.
- Datasets incorpora las composiciones apiladas de género y seniority.

## 2026-12-10 — v0.3.0: salarios solo con dólar oficial

- Todos los salarios se calculan con **dólar oficial**.
- Se removieron las columnas MEP del dataset y del sitio.
- Se eliminó el toggle Oficial/MEP del Tablero.
- El dataset pasó a **48 columnas**.
- `tipo_cambio.csv` ahora contiene solo oficial y EUR/USD.

## 2026-12-11 — Recursos externos y podcast

- Se agregó la sección **Más allá de los datos** al final del landing del Tablero.
- **Informes sobre las encuestas**: botón externo a la página de informes de WIGAR.
- **Notas del parche**: sección `#podcast` con los tres episodios y la conducción de Karen Vazquez.
- Las miniaturas de YouTube se resuelven solas desde `i.ytimg.com` (`maxresdefault`, con `mqdefault` de respaldo), sin API key ni trabajo manual.
- Se agregó el enlace a la playlist completa.

## 2026-12-11 — Textos editables con tags

- Los textos del Tablero se movieron a `textos.md`, un archivo único con bloques `### tNNN`.
- Cada texto arranca con `tag NNN ·` y el sitio muestra un chip con ese número para ubicarlo.
- Al borrar el prefijo `tag NNN ·`, el chip desaparece y el texto queda igual.
- Se pueden dejar instrucciones entre `[ ]` dentro del texto; se ven en el sitio hasta procesarlas.
- Los títulos de los gráficos también salen de `textos.md` (el tag se dibuja en la esquina del SVG).
- Quedan fuera: etiquetas de ejes y leyendas de los gráficos, y los menús de navegación.

## 2026-12-11 — Revisión de textos y ajustes de gráficos

- Se aplicaron las instrucciones dejadas en `textos.md` (hipervínculos, explicación de mediana, P10/P50/P90, outliers, tildes).
- Se quitó la sección **Síntesis**, su ruta y sus textos.
- “Quiero verlo todo” pasó a ser el panel **06**, con el estilo de los temas.
- Salario mediano por año: el monto se muestra dentro de la barra.
- Salario por seniority: sin `n=` y sin la barra de “No aplica”.
- Se reemplazó “Salario por modalidad” por una barra horizontal apilada de modalidad por seniority.
- Se cambió “ola” por “año” o “edición” en los textos visibles.
- Se quitó la píldora “Dólar oficial”.
- Los textos reescritos volvieron a llevar su tag para una nueva revisión.

## 2026-12-15 — Explorador de cruces

- Se agregó un bloque **Explorador de cruces** en la portada, entre las tarjetas de temas y “Más allá de los datos”.
- Cruza dos variables homologadas (eje Y y eje X) para el año del selector global (2023-2025), con métricas de recuento, % por fila y % por columna.
- El build genera `docs/data/explorador.json` (derivado del wide, sin `resp_id` ni salario puntual) con 25 variables, incluidos **tramos de salario** y **provincia** (26 al sumar `estado_formacion_vj_h`).
- Filtro **Solo quienes trabajan en la industria** activado por defecto.
- Las celdas con 1-4 casos se muestran igual, en gris tenue y con asterisco (decisión del usuario).
- Cruces sugeridos, invertir ejes, restablecer y descarga CSV.
- Textos nuevos en `textos.md` con tags `t300`-`t321`.
- Corrección: el explorador pasó a una página propia (`explorador.html`) que se abre en una pestaña nueva desde el Tablero; los datos se cargan desde `assets/explorador-data.js` para que funcione también abriendo el sitio desde el disco (sin servidor) y ya no dependa de `fetch`.

## 2026-12-15 — Explorador: ajustes y nueva variable

- Se agregó `estado_formacion_vj_h` (estado de la formación de grado en videojuegos): 2023-2024 desde "Estado de la formación específica en videojuegos" y 2025 desde "¿Finalizaste la carrera de grado?". El dataset pasa a **49 columnas** y a `v0.4.0`.
- El explorador ahora considera siempre solo a quienes trabajan en la industria (se quitó el filtro).
- Se quitaron la métrica de recuento y la descarga CSV; quedan % por fila y % por columna.
- Los totales muestran porcentajes: 100% en el total de cada fila/columna según la métrica y 100% en el total general.
- Cruces sugeridos nuevos: género × seniority, género × violencia, género × formación de grado en videojuegos, género × área principal y género × equidad salarial.
- Se quitaron los textos `t307`, `t312` y `t316`.
- Se renombró “Explorador de cruces” a **“Explorador de variables”** y “Cruces sugeridos” a **“Combinaciones sugeridas”**.
- Los botones de métrica ahora indican con un ícono de flecha (derecha para fila, abajo para columna) dónde están los totales.

## 2026-12-16 — Bloque 07: Caracterización Socio-Demográfica (2025)

- Se agregó el bloque **Caracterización Socio-Demográfica** al Tablero (tarjeta 07), con cinco gráficos: participación por género, edad, jurisdicción de residencia, máximo nivel educativo y forma de trabajo (remoto/híbrido/presencial).
- Los gráficos usan la muestra de análisis 2025 de **418 personas**: 373 trabajando activamente en el sector y 45 con hasta seis meses desempleadas, sobre 501 respuestas totales. Muestra no probabilística y por conveniencia.
- Se mantiene el dataset publicado sin cambios: el filtro se aplica en `scripts/build_site.py` mediante `situacion_laboral`.
- Se reenumeraron las tarjetas de recursos (“Informes” 08, “Notas del parche” 09) y los textos nuevos usan tags `t200`-`t214`.

## 2026-12-16 — Bloque 08: Formación (2025)

- Se agregó el panel **Formación** al Tablero (tarjeta 08) con cuatro gráficos a ancho completo: vía de aprendizaje, formación de grado en videojuegos por género (barras verticales apiladas), tipo de institución (pública, privada o mixta) y listado de instituciones con 5 o más menciones.
- Se agregó la variable `tipo_institucion_formacion_h` al wide (50 columnas) y `via_aprendizaje` a la tabla larga de multiselección; `python -m etl.run_all` regenera dataset, diccionario, schema, QA y provenance.
- Las instituciones se publican solo como agregado en `data/instituciones_formacion_2025.csv` (institución, menciones), sin `resp_id`; la institución por respuesta sigue fuera del microdatos.
- El panel usa la muestra 2025 de 418 personas (373 trabajando + 45 con hasta 6 meses desempleadas). Dataset y sitio pasan a `v0.5.0`; textos nuevos `t215`-`t227`.

## 2026-12-16 — v0.6.0: Condiciones de trabajo y ampliación de temas

- **Clima laboral** pasó a llamarse **Condiciones de trabajo** (`#condiciones`) y sumó pluriempleo, perfil de la empresa/institución/cliente (actividad y origen), tipo de contrato, conformidad contractual, tipo de aporte, aportes jubilatorios en torta, duración de la jornada, protocolo de género y derechos laborales (13 ítems).
- **Paridad de género**: se agregaron horas extras por género, acciones de género de los últimos 12 meses por género y existencia de protocolo de género.
- **Roles**: nuevo gráfico interactivo de distribución de género por área con selección de hasta 3 áreas; preseleccionadas Arte, Desarrollo y Management.
- **Caracterización Socio-Demográfica**: se agregaron antigüedad en la industria y nivel de experiencia.
- **Salarios**: se agregó moneda principal de cobro (2025).
- **Comunidad**: se agregó el gráfico de sentidos asociados a la idea de comunidad (respuesta abierta categorizada en ejes temáticos, sin publicar el texto original) y se actualizó el título de ingresos por publicación de videojuegos independientes.
- Se sumaron 7 variables 2025 al wide (57 columnas) y `accion_genero` a la tabla larga; `python -m etl.run_all` regeneró dataset, diccionario, schema, QA y provenance.

## 2026-12-16 — v0.6.1: correcciones de coherencia

- Datasets calcula los conteos desde los datos: 1.828 respuestas, 57 variables y 9.126 filas de multiselección (antes mostraba 7.510).
- La cobertura salarial, los outliers y la missingness se calculan sobre la base de análisis (`trabaja` o `trabajo_reciente`) y se muestran las respuestas totales.
- La versión vive en `etl/__init__.py` (`__version__`); se actualizaron `pyproject.toml`, `CITATION.cff` y el User-Agent de `fetch_fx.py`.
- `build_site.py` vuelve a ser compatible con Python 3.10/3.11 y se agregó lint con `ruff` y matriz de Python en CI.
- Se alinearon `privacidad.md`, el grupo “Condiciones” del diccionario y los placeholders `{n}`, `{n_trabaja}`, `{n_reciente}` y `{total_2025}` en `textos.md`.
- `schema.json`, `tipo_cambio.csv` y `tipo_cambio_diario.csv` se verifican en provenance/checksums; se publican `tipo_cambio_diario.csv` y `explorador.json` en Datasets.
- Se agregaron `tests/test_coherencia.py` y tests de versión, coherencia y cifras; CI verifica que `docs/` coincide con el build.

### Refactor del sitio y accesibilidad (Fase 3)

- `scripts/build_site.py` se dividió en módulos `site_config`, `site_data`, `site_text`, `site_explorer`, `site_charts`, `site_topics`, `site_pages`, `site_markdown` y `site_assets`; `build_site.py` conserva la API pública y el punto de entrada `python scripts/build_site.py`.
- El refactor se validó contra la huella sha256 de `docs/` previa: 0 cambios de salida.
- Todas las páginas suman `meta description`, `link canonical`, Open Graph, Twitter Card, favicon SVG, skip link, `aria-current="page"` en la navegación, foco visible, tablas con `scope="col"`/`scope="row"` y estilos `prefers-reduced-motion: reduce`.
- Se generan `robots.txt`, `sitemap.xml` y `assets/favicon.svg`; los tests de sitio cubren metadatos y accesibilidad.

## Estado actual

- v0.6.1 local, sin git.
- Dataset wide con 57 columnas.
- ETL reproducible y tests pasando.
- Salario limpio sobre base de análisis: 2022a 84,9%; 2022b 48,3%; 2023 43,8%; 2024 80,5%; 2025 70,8%.
- 2022b y 2023 tienen una tasa alta de outliers salariales porque parte de las respuestas cargó el mensual en el campo por hora.

## Pendientes antes de publicar

1. Revisar a mano 20-30 salarios de 2024/2025 contra el texto original.
2. Revisar 2022b: confirmar si se consigue el formulario original para decodificar género, provincia, educación, seniority y moneda.
3. Decidir si se agrega una variante "salario mensual asumido" para 2022b/2023.
4. Revisar que no quede ningún dato personal en las columnas publicadas.
5. `git init`, `.gitignore`, primer commit.
6. Crear el repo público y activar Pages.
7. DOI en Zenodo (opcional).

## Registro de modelos

Ver [`modelos.md`](modelos.md).

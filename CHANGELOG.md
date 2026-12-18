# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).
El dataset usa versionado semántico: `MAJOR.MINOR.PATCH`.

## [Sin publicar]

### Corregido

- Los hashes de `data/provenance.json` se calculan con fin de línea normalizado (LF), igual que `scripts/checksums.py --check`: con `core.autocrlf=true` en Windows se hasheaban bytes CRLF y el CI en Linux fallaba con 7 salidas “CAMBIA”. `etl/utils.py:sha256_file` centraliza el cálculo y `tests/test_coherencia.py` valida `provenance.json` contra las salidas.

### Agregado

- Cartel “🚧 Sitio en desarrollo · Versión de prueba, puede contener errores” en todas las páginas del sitio, controlado por `SITE_IN_DEVELOPMENT = True` en `scripts/site_config.py` (texto editable `t323` en `textos.md`). Mientras la bandera esté activa, todas las páginas incluyen `<meta name="robots" content="noindex, nofollow">` para que la maqueta no se indexe en buscadores.
- `.gitignore` ignora `.ruff_cache/` y `.pytest_cache/`.

## [0.6.1] – 2026-12-16

### Corregido

- `datasets.html` mostraba **7.510** filas de multiselección cuando el dataset tiene **9.126**, y los conteos de respuestas y variables estaban hardcodeados; ahora se calculan desde los datos.
- La cobertura salarial, los outliers y la missingness se calculan sobre la base de análisis (`situacion_laboral` en `trabaja` o `trabajo_reciente`): 2025 pasa de 59,1% a **70,8%** (296/418), 2024 de 62,8% a **80,5%** (383/476) y 2022b de 29,3% a **48,3%** (127/263). Se muestran también las respuestas totales.
- `scripts/make_qa_sample.py` ya no referencia la columna MEP eliminada en v0.3.
- Versión unificada en `etl/__init__.py` (`__version__`): `pyproject.toml` y `CITATION.cff` actualizados a 0.6.1; `fetch_fx.py` usa la versión como User-Agent.
- `build_site.py` vuelve a ser compatible con Python 3.10/3.11: se eliminó una f-string con backslash inválida antes de 3.12.
- `docs/privacidad.md` se alineó con la decisión de mostrar las celdas de 1 a 4 casos marcadas en el explorador; se reemplazó “clima” por “condiciones de trabajo” y se agregaron las acciones de género a la tabla larga publicada.
- `schema.json`, `tipo_cambio.csv` y `tipo_cambio_diario.csv` se verifican en provenance/checksums; `tipo_cambio_diario.csv` y `explorador.json` se declaran en `datapackage.json` y en la página Datasets; `tipo_cambio_diario.csv` se copia a `docs/data/`.
- `fetch_fx.py` calcula el rango EUR/USD hasta la fecha actual en lugar de un fin fijo (2026-12-31).

### Cambiado

- Los valores `n=418`, 373, 45 y 501 de `textos.md` pasan a placeholders (`{n}`, `{n_trabaja}`, `{n_reciente}`, `{total_2025}`) calculados desde el dataset.
- El grupo “Clima” del diccionario, codebook y explorador pasa a llamarse “Condiciones”.
- CI: matriz Python 3.10 y 3.12, lint con `ruff`, verificación de que `docs/` coincide con el build, y tests de versión, coherencia, provenance y cifras.
- `scripts/build_site.py` se dividió en módulos `scripts/site_*.py` sin cambiar la salida publicada en `docs/`; `build_site.py` mantiene la API pública y el punto de entrada.

### Agregado

- Metadatos y accesibilidad del sitio: `meta description`, canonical, Open Graph, Twitter Card, favicon SVG, skip link, `aria-current`, foco visible, `scope` en tablas, `prefers-reduced-motion`, `robots.txt` y `sitemap.xml`.

## [0.6.0] — 2026-12-16

### Agregado

- **Condiciones de trabajo** reemplaza a **Clima laboral** (`#condiciones`) e incorpora: pluriempleo, actividad y origen de la empresa, tipo de contrato, conformidad con la condición contractual, tipo de aporte, aportes jubilatorios (gráfico de torta), duración de la jornada, protocolo de género y derechos laborales.
- Nuevas variables 2025 en el wide (dataset pasa a **57 columnas**): `actividad_empresa_h`, `origen_empresa_h`, `tipo_aporte_h`, `aportes_jubilatorios_h`, `horas_extras_h`, `conformidad_contratacion_1_5` y `sentido_comunidad_h`.
- Variable de multiselección `accion_genero` en `encuesta_wigar_multiselect.csv` para las acciones de género de los últimos 12 meses.
- **Paridad de género**: horas extras por género, acciones de género por género y existencia de protocolo de género.
- **Roles**: gráfico interactivo de distribución de género por área, con selección de hasta 3 áreas (Arte, Desarrollo y Management preseleccionadas).
- **Caracterización Socio-Demográfica**: antigüedad en la industria y nivel de experiencia.
- **Salarios**: gráfico de moneda principal de cobro (2025).
- **Comunidad**: sentidos asociados a la idea de comunidad y título actualizado del gráfico de ingresos por publicación de videojuegos independientes.

### Cambiado

- La respuesta abierta breve sobre “comunidad” se categoriza en ejes temáticos (`sentido_comunidad_h`); no se publica el texto original.
- Textos nuevos con tags `t228`-`t261`.

## [0.5.0] — 2026-12-16

### Agregado

- Bloque **Caracterización Socio-Demográfica** (2025) en el Tablero: participación por género, edad, jurisdicción de residencia, máximo nivel educativo y forma de trabajo.
- Bloque **Formación** (2025, muestra n=418): vía de aprendizaje, formación de grado en videojuegos por género (barras verticales apiladas), tipo de institución (pública, privada o mixta) y listado agregado de instituciones.
- Nueva variable `tipo_institucion_formacion_h` (2025): el dataset pasa a **50 columnas**.
- Variable de multiselección `via_aprendizaje` en `encuesta_wigar_multiselect.csv`.
- Archivo agregado `data/instituciones_formacion_2025.csv` con menciones por institución (sin vínculo a `resp_id`; la institución sigue fuera del microdatos).
- Criterio de muestra 2025 documentado: 418 personas (373 trabajando activamente en el sector y 45 con hasta seis meses desempleadas) sobre 501 respuestas; muestra no probabilística y por conveniencia.

## [0.4.0] — 2026-12-15

### Agregado

- **Explorador de variables**: página propia (`explorador.html`) que se abre en una pestaña nueva desde el Tablero, con tabla dinámica de dos variables homologadas por año, % por fila, % por columna, combinaciones sugeridas y tramos de salario.
- Los datos del explorador se incluyen en `assets/explorador-data.js` para que la tabla cargue también abriendo el sitio desde el disco (sin servidor).
- Nueva variable `estado_formacion_vj_h` (estado de la formación de grado en videojuegos, 2023-2025): el dataset pasa a **49 columnas**.
- Gráfico de evolución del salario por área con selector de área.
- Cruces de comunidad: comunidad × game jams, industria × juegos publicados y comunidad × ingresos.
- Conformidad con el sueldo como barra apilada de la escala 1-5, con explicación de los extremos.

### Cambiado

- El explorador considera siempre solo a quienes trabajan en la industria; se quitó el filtro.
- Se quitó la métrica de recuento y la descarga CSV; quedan % por fila y % por columna.
- Los totales del explorador muestran porcentajes (100% donde corresponde).
- Combinaciones sugeridas: género × seniority, género × violencia, género × formación de grado en videojuegos, género × área y género × equidad salarial.
- En los botones de métrica, un ícono de flecha (→ / ↓) indica hacia dónde están los totales.
- Se quitaron los KPIs de Salarios, Paridad y Clima.
- Se quitó el gráfico de comunidad; los tres gráficos restantes ocupan una columna completa.
- Arte y Desarrollo usan colores distintos en la serie de participación por área.
- Se ampliaron las explicaciones de mediana, brecha salarial y cambio de la pregunta de violencia.
- “Quiero verlo todo” usa la cantidad real de temas.
- El pie de página incluye autoría y el enlace al registro de uso de IA.
- El bloque de bienvenida se movió al final de la portada y ya no empieza con “¡Bienvenide!”.
- En la distribución salarial, P10 y P90 indican “quienes menos cobran” y “quienes más cobran”.

## [0.3.0] — 2026-12-10

### Agregado

- Mensaje de bienvenida al comienzo del Tablero, con aviso de proyecto en desarrollo, uso de IA y correo de contacto.
- Sección **Más allá de los datos** con accesos a los informes y a **Notas del parche**.
- Página `#podcast` con los tres episodios, miniaturas automáticas de YouTube y enlace a la playlist.
- Sistema de textos editables en `textos.md`: cada bloque lleva un `tag NNN` visible; al borrar el prefijo, el chip desaparece del sitio.
- Se quitó **Síntesis**: “Quiero verlo todo” pasó a ser el panel 06, con el mismo estilo que los temas.
- Salario mediano por año con el monto dentro de la barra.
- Salario por seniority sin `n=` y sin la barra de “No aplica”.
- “Salario por modalidad” se reemplazó por barras horizontales apiladas de modalidad dentro de cada seniority.
- Se reemplazó “ola” por “año” o “edición” en el sitio, y se quitó la píldora “Dólar oficial”.

### Cambiado

- Todos los salarios se calculan solo con **dólar oficial**.
- Se eliminó el toggle Oficial/MEP del Tablero y las columnas MEP del dataset.
- El dataset pasó de 51 a 48 columnas.
- `tipo_cambio.csv` ahora contiene solo oficial y EUR/USD.

## [0.2.0] — 2026-12-10

### Agregado

- 10 variables nuevas: liderazgo, liderazgo por género, tipo de contrato, multiempleo, conciliación, protocolo de género, comunidad, game jams, juegos publicados e ingresos por publicación.
- Navegación del Tablero por 5 temas + Síntesis + Quiero verlo todo.
- Calidad del dato se movió a Datasets, con selector 2022b-2025.
- Selector global sticky de año (2023-2025) y Oficial/MEP, con 2025 por defecto.
- Series con el año elegido resaltado.
- Composiciones apiladas de género y seniority en Datasets.
- Intro del Tablero con objetivo, anonimato y enlace a informes.
- Rediseño visual con la estética del informe: violeta oscuro, lima, magenta y Montserrat.

### Corregido

- `situacion_registro_h` de 2024: 135 respuestas “NO, No tengo trabajo registrado” se clasificaban como registradas.

## [0.1.0] — 2026-12-10

### Agregado

- ETL para las cinco olas (2022a, 2022b, 2023, 2024, 2025).
- Dataset wide con 1.828 respuestas y 41 variables.
- Tabla larga de multiselección (áreas, violencia, beneficios).
- Salario en USD/hora con dólar oficial y MEP.
- Diccionario, schema JSON y provenance con hashes.
- Reporte de calidad.
- Tests de salario, homologaciones, esquema y privacidad.
- Sitio estático para GitHub Pages.

### Cambiado

- El sitio se reorganizó en **Tablero** (`index.html`) y **Datasets** (`datasets.html`).
- El salario mediano tiene toggle entre dólar oficial y MEP.
- El gráfico de género pasó a barras horizontales.
- El gráfico de área principal tiene selector deslizable Total / 2023 / 2024 / 2025.
- El Tablero excluye 2022a de los visores generales por n=54; Datasets lo conserva como contexto.

### Decisiones

- Datos CC BY 4.0; código MIT.
- 2022b deja vacías las homologaciones no decodificables.
- No se imputan salarios; los outliers se marcan.
- Raw fuera del repositorio público.

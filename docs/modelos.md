# Modelos y herramientas

Registro de los modelos de IA usados para construir y mantener este repositorio.
Toda sesión que modifique datos, ETL o documentación agrega una fila.

## Convenciones

- **Harness**: OpenCode.
- **Modelo**: nombre y versión exactos.
- **Alcance**: qué se hizo.
- **Artefactos**: archivos creados o modificados.

## Registro

| Fecha | Modelo | Proveedor | Alcance | Artefactos |
|---|---|---|---|---|
| 2026-12-10 | DeepSeek V4.1 Flash 1017 | opencode-go | Revisión del estado, definición de alcance, ETL v0.1, QA, tests y sitio | `etl/`, `data/`, `qa/`, `docs/`, `tests/`, `scripts/` |
| 2026-12-10 | DeepSeek V4.1 Flash 1017 | opencode-go | v0.2: 10 variables nuevas, fix de registro 2024, navegación por temas, selector de año y síntesis | `etl/`, `data/`, `docs/`, `scripts/`, `tests/` |
| 2026-12-10 | DeepSeek V4.1 Flash 1017 | opencode-go | v0.3: salarios solo con dólar oficial, remoción de MEP y rediseño visual | `etl/`, `data/`, `docs/`, `scripts/`, `tests/` |
| 2026-12-10 | DeepSeek V4.1 Flash 1017 | opencode-go | Bienvenida al inicio del Tablero, marca “Dólar oficial” debajo de los gráficos salariales y fix de acentos | `scripts/`, `docs/`, `tests/`, `CHANGELOG.md` |
| 2026-12-11 | DeepSeek V4.1 Flash 1017 | opencode-go | Recursos externos: informes y podcast Notas del parche con miniaturas automáticas de YouTube | `scripts/`, `docs/`, `tests/`, `CHANGELOG.md` |
| 2026-12-11 | DeepSeek V4.1 Flash 1017 | opencode-go | Textos del Tablero centralizados en `textos.md` con tags visibles para revisión manual | `textos.md`, `scripts/`, `tests/`, `docs/`, `AGENTS.md` |
| 2026-12-11 | DeepSeek V4.1 Flash 1017 | opencode-go | Revisión de textos, baja de Síntesis, gráficos de salario y modalidad por seniority | `textos.md`, `scripts/`, `tests/`, `docs/` |
| 2026-12-14 | DeepSeek V4.1 Flash 1017 | opencode-go | Procesamiento de instrucciones de revisión: KPIs fuera, explicaciones de mediana y violencia, escala 1-5, evolución por área, cruces de comunidad, pie de página y reubicación del bloque de bienvenida | `textos.md`, `scripts/`, `tests/`, `docs/`, `CHANGELOG.md` |
| 2026-12-15 | DeepSeek V4.1 Flash 1017 | opencode-go | Explorador de cruces en el Tablero: JSON derivado con variables homologadas, tabla dinámica de dos ejes, métricas, tramos de salario, provincia, filtro de industria, CSV | `textos.md`, `scripts/`, `tests/`, `docs/`, `CHANGELOG.md`, `AGENTS.md` |
| 2026-12-15 | DeepSeek V4.1 Flash 1017 | opencode-go | Explorador a página propia (`explorador.html`) abierta en pestaña nueva; datos embebidos en JS para funcionar sin servidor | `textos.md`, `scripts/`, `tests/`, `docs/`, `CHANGELOG.md`, `AGENTS.md` |
| 2026-12-15 | DeepSeek V4.1 Flash 1017 | opencode-go | Nueva variable `estado_formacion_vj_h` (dataset 49 columnas, v0.4.0) y ajustes del explorador: solo industria, sin recuento ni CSV, totales en %, nuevos cruces sugeridos | `etl/`, `data/`, `qa/`, `textos.md`, `scripts/`, `tests/`, `docs/`, `CHANGELOG.md`, `AGENTS.md`, `README.md`, `datapackage.json` |
| 2026-12-15 | DeepSeek V4.1 Flash 1017 | opencode-go | Renombre: “Explorador de variables” y “Combinaciones sugeridas” | `textos.md`, `scripts/`, `tests/`, `docs/`, `CHANGELOG.md`, `AGENTS.md` |
| 2026-12-15 | DeepSeek V4.1 Flash 1017 | opencode-go | Flechas en los botones de métrica (% por fila →, % por columna ↓) | `textos.md`, `docs/`, `CHANGELOG.md` |
| 2026-12-15 | DeepSeek V4.1 Flash 1017 | opencode-go | Flecha de métrica como ícono SVG con color del tema, más visible que el glifo de texto | `scripts/`, `textos.md`, `tests/`, `docs/`, `CHANGELOG.md` |
| 2026-12-16 | DeepSeek V4.1 Flash 1214 | opencode-go | Bloque 07 “Caracterización Socio-Demográfica” (2025) con muestra de 418 personas y gráficos de género, edad, jurisdicción, nivel educativo y forma de trabajo | `textos.md`, `scripts/build_site.py`, `docs/`, `tests/test_site.py`, `CHANGELOG.md`, `AGENTS.md` |
| 2026-12-16 | DeepSeek V4.1 Flash 1214 | opencode-go | Bloque 08 “Formación” (2025, n=418): vía de aprendizaje, formación de grado por género, tipo de institución e instituciones; nueva variable `tipo_institucion_formacion_h`, long `via_aprendizaje` y agregado de instituciones (v0.5.0, 50 columnas) | `etl/`, `data/`, `qa/`, `textos.md`, `scripts/build_site.py`, `docs/`, `tests/`, `CHANGELOG.md`, `AGENTS.md`, `README.md`, `datapackage.json` |
| 2026-12-16 | DeepSeek V4.1 Flash 1214 | opencode-go | Condiciones de trabajo (reemplaza Clima laboral) con pluriempleo, empresa, contratación, aportes, jornada, derechos, protocolo; ampliaciones en Paridad, Roles (selector de hasta 3 áreas), Caracterización, Salarios y Comunidad; 7 variables nuevas 2025 y long `accion_genero` (v0.6.0, 57 columnas) | `etl/`, `data/`, `qa/`, `textos.md`, `scripts/build_site.py`, `docs/`, `tests/`, `CHANGELOG.md`, `AGENTS.md`, `README.md`, `datapackage.json` |
| 2026-12-16 | DeepSeek V4.1 Flash 1214 | opencode-go | Ajustes visuales del Tablero: separación entre tarjetas de gráfico, textos a ancho completo, tarjetas de temas ocultas sin datos para el año elegido, “Quiero verlo todo” al final de los tópicos, nuevas consignas de Caracterización y Formación, chips de tags ocultos | `scripts/build_site.py`, `textos.md`, `tests/test_textos.py`, `docs/` |
| 2026-12-16 | DeepSeek V4.1 Flash 1214 | opencode | Correcciones de coherencia (v0.6.1): conteos dinámicos en Datasets, cobertura sobre base de análisis, versión única, compatibilidad Python 3.10, privacidad alineada, `n` en textos como placeholders, provenance/datapackage ampliados, CI con lint y matriz de Python, tests de coherencia | `etl/__init__.py`, `etl/run_all.py`, `etl/dictionary.py`, `etl/mappings.py`, `etl/salary.py`, `scripts/build_site.py`, `scripts/fetch_fx.py`, `scripts/make_qa_sample.py`, `textos.md`, `tests/`, `.github/workflows/ci.yml`, `pyproject.toml`, `CITATION.cff`, `data/`, `qa/`, `docs/`, `CHANGELOG.md`, `README.md`, `AGENTS.md`, `datapackage.json` |
| 2026-12-16 | DeepSeek V4.1 Flash 1214 | opencode | Fase 3: división de `build_site.py` en módulos `site_*` sin cambiar `docs/`; mejoras de accesibilidad y metadatos (description, canonical, Open Graph, Twitter Card, skip link, `aria-current`, foco visible, scope en tablas, reduced motion, favicon, `robots.txt`, `sitemap.xml`) | `scripts/build_site.py`, `scripts/site_config.py`, `scripts/site_data.py`, `scripts/site_text.py`, `scripts/site_explorer.py`, `scripts/site_charts.py`, `scripts/site_topics.py`, `scripts/site_pages.py`, `scripts/site_markdown.py`, `scripts/site_assets.py`, `tests/test_textos.py`, `tests/test_site.py`, `docs/`, `docs/decisiones.md`, `docs/modelos.md`, `docs/proceso.md`, `CHANGELOG.md`, `AGENTS.md` |
| 2026-12-18 | DeepSeek V4.1 Flash 1214 | opencode | Normalizar fin de línea (LF) en los hashes de provenance y en `checksums.py` para que el CI pase en Linux; test que valida `provenance.json` contra las salidas | `etl/utils.py`, `etl/run_all.py`, `scripts/checksums.py`, `tests/test_coherencia.py`, `data/provenance.json`, `docs/`, `docs/decisiones.md`, `docs/modelos.md`, `CHANGELOG.md` |
| 2026-12-18 | DeepSeek V4.1 Flash 1214 | opencode | Cartel “Sitio en desarrollo” y `noindex` en todas las páginas; preparación del repo para publicar la maqueta en GitHub Pages (`.gitignore` para cachés) | `scripts/site_config.py`, `scripts/site_pages.py`, `scripts/site_assets.py`, `tests/test_site.py`, `textos.md`, `.gitignore`, `docs/`, `docs/decisiones.md`, `docs/modelos.md`, `CHANGELOG.md` |
| 2026-12-04 | Por confirmar | Por confirmar | Crosswalk de columnas y mapeo inicial | `mapeo/` |

## Notas

- El trabajo de `mapeo/` es anterior a esta sesión y no dejó registro del modelo usado. Completar cuando se confirme.
- Este registro no es una garantía de calidad: es provenance. Los tests y el reporte de calidad son la verificación.

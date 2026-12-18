# AGENTS.md

## Misión

Este repositorio publica un dataset anónimo y documentado de la Encuesta a Trabajadores de la Industria de Videojuegos de Argentina (WIGAR), con cinco olas: 2022a, 2022b, 2023, 2024 y 2025.

El objetivo no es "tener los CSV": es entregar una base limpia, reproducible y citable, con diccionario, metodología y reporte de calidad.

## Mapa del repo

- `bases de datos/`: CSV crudos. **No se modifican y no se publican.**
- `textos.md`: **textos editables del Tablero**. Cada bloque lleva `tag NNN ·`; al borrar ese prefijo desaparece el chip del sitio. Es el único archivo para cambiar la redacción.
- `mapeo/`: crosswalk de columnas original. Se mantiene como provenance.
- `etl/`: código del ETL. Es la fuente de verdad del dataset.
- `data/`: salidas públicas (wide, multiselect, diccionario, schema, provenance, tipos de cambio, instituciones_formacion_2025).
- `qa/`: reporte de calidad generado.
- `docs/`: documentación y sitio de GitHub Pages.
  - `docs/index.html`: **Tablero** guiado por 5 temas + acceso al **Explorador de variables** + **Quiero verlo todo** (panel 06) + bloque 07 **Caracterización Socio-Demográfica** (2025, muestra n=418) + bloque 08 **Formación** (2025, muestra n=418) + **Más allá de los datos** (informes y podcast). Selector global sticky de año. Salarios con dólar oficial.
  - `docs/explorador.html`: **Explorador de variables** (página propia, se abre en pestaña nueva desde el Tablero).
  - `docs/index.html#salarios`, `#paridad`, `#condiciones`, `#roles`, `#comunidad`, `#todo`, `#caracterizacion`, `#formacion`, `#podcast`; el acceso al explorador es el bloque `#explorador`.
  - La muestra de análisis de 2025 para `#caracterizacion`, `#formacion` y los nuevos gráficos 2025 de los demás temas son las 418 personas con `situacion_laboral` en `trabaja` (373) o `trabajo_reciente` (45). El dataset conserva las 501 filas 2025.
  - `docs/data/explorador.json` y `docs/assets/explorador-data.js`: datos derivados que consume el explorador (se generan en `build_site.py`; no editar a mano).
  - `docs/datasets.html`: **Datasets** (descargas, composición, **Calidad del dato**, cobertura y tipos de cambio).
- `scripts/`: descarga de tipos de cambio, build del sitio (`build_site.py` como fachada y módulos `site_*.py`), verificación de provenance.
- `tests/`: tests de salario, homologaciones, esquema, privacidad y sitio.

## Reglas de oro

1. No editar `bases de datos/` ni `mapeo/`.
2. No publicar texto libre, timestamps exactos, localidad, empresa, IDs originales ni roles en texto.
3. No imputar salarios. Los valores dudosos se marcan con `salary_flag`.
4. El ETL tiene que ser determinístico y correr desde cero con `python -m etl.run_all`.
5. Toda decisión nueva se registra en `docs/decisiones.md` y, si cambia el contrato, en este archivo.
6. Toda sesión que modifique datos, ETL o documentación se registra en `docs/modelos.md`.
7. Los datos son CC BY 4.0; el código es MIT.

## Comandos

```bash
# 1. Tipos de cambio (requiere red; el resultado se commitea)
python scripts/fetch_fx.py

# 2. Dataset
python -m etl.run_all

# 3. Tests
python -m unittest discover -s tests -v

# 4. Sitio local
python scripts/build_site.py
# Abrir docs/index.html

# 5. Verificar hashes de los CSV crudos
python scripts/checksums.py

# 6. Lint (opcional, requiere ruff)
python -m ruff check .
```

## Contratos de datos

- Entrada: `bases de datos/*.csv`, UTF-8, una fila por respuesta. **No se publican**: el repo público no incluye el raw.
- Las posiciones de columna están en `etl/config.py` y se verificaron contra `mapeo/crosswalk_completo.csv`.
- Salida wide: una fila por respuesta, 57 columnas, `resp_id` único.
- Salida long: `(resp_id, ola, variable, opcion)` para `area`, `violencia_motivo`, `beneficio`, `via_aprendizaje` y `accion_genero`.
- `data/diccionario.csv` es la fuente de verdad de las variables publicadas.
- `data/tipo_cambio.csv` fija los tipos de cambio usados por ola.
- En CI no se corre el ETL: se testea y se regenera el sitio desde `data/`. El ETL completo requiere los CSV crudos privados.
- La versión del proyecto vive en `etl/__init__.py` (`__version__`); ETL, sitio, `pyproject.toml`, `CITATION.cff` y `README.md` deben coincidir (lo verifica `tests/test_coherencia.py`).
- Los porcentajes de cobertura salarial, outliers y missingness se calculan sobre la base de análisis (`situacion_laboral` en `trabaja` o `trabajo_reciente`), no sobre todas las respuestas.

## Decisiones inamovibles (v0.1)

- Dataset público de microdatos anonimizados.
- Cinco olas con `calidad_ola` (`alta`, `media`, `baja`).
- Salario en USD/hora con dólar oficial.
- 2022b conserva códigos en `genero` y deja vacías las homologaciones no decodificables.
- 2022a entra como contexto (n=54), no como punto de tendencia.
- Licencia de datos CC BY 4.0; código MIT.
- Sitio estático en `docs/`, publicado con GitHub Pages.

## Trampas conocidas

- **2022b**: 33 encabezados vacíos y 8 preguntas codificadas sin etiqueta. No inventar etiquetas.
- **2022b**: la columna 26 es una banda salarial 1-11, no un monto.
- **2022b / 2023**: parte de las respuestas cargó el salario mensual en el campo por hora. Se marcan como `outlier`.
- **2024 / 2025**: el salario es texto libre. El parser usa la moneda declarada como pista cuando el texto no la trae.
- **2024 / 2025**: incluyen personas que no trabajan en la industria. Filtrar por `trabaja_industria` o `situacion_laboral` antes de calcular porcentajes.
- **2025**: la columna 60 trae `#N/A` y `#REF!`; se usa como respaldo del texto libre.
- **2025**: la pregunta de seniority no ofrece Lead ni Dirección por separado. Para comparar con 2023/2024, agrupar Senior + Lead + Dirección.
- **2024**: `situacion_registro_h` se corrigió para que “NO, No tengo trabajo registrado” no caiga como registrado.
- **2022a**: no pregunta edad ni área cerrada.

## Checklist antes de commitear

- [ ] `python -m etl.run_all` corre sin errores.
- [ ] `python -m unittest discover -s tests -v` pasa.
- [ ] `python scripts/build_site.py` corre sin errores.
- [ ] No hay columnas de texto libre en `data/encuesta_wigar_wide.csv`.
- [ ] `data/diccionario.csv` cubre todas las columnas publicadas.
- [ ] `docs/modelos.md` tiene la sesión actual.
- [ ] `CHANGELOG.md` refleja el cambio si cambia el dataset.

## Cómo extender

### Nueva ola

1. Agregar el CSV a `bases de datos/`.
2. Agregar el marcador de archivo y las posiciones en `etl/config.py`.
3. Agregar la ola a `WAVES` y `CALIDAD_OLA`.
4. Correr `python scripts/fetch_fx.py` para incorporar el período.
5. Agregar tests de la ola nueva.
6. Actualizar `docs/proceso.md`, `docs/decisiones.md` y `CHANGELOG.md`.

### Nueva variable

1. Agregarla a `OUTPUT_COLUMNS` en `etl/config.py`.
2. Normalizarla en `etl/run_all.py` (y `etl/mappings.py` si aplica).
3. Agregarla a `etl/dictionary.py`.
4. Agregar un test de esquema.
5. Regenerar dataset, QA y sitio.

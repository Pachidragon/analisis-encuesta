# Encuesta WIGAR — dataset público

Dataset anónimo y documentado de la **Encuesta a Trabajadores de la Industria de Videojuegos de Argentina**, con cinco olas: 2022a (Ene-May), 2022b (Jun-Dic), 2023, 2024 y 2025.

- **Dataset**: [`data/encuesta_wigar_wide.csv`](data/encuesta_wigar_wide.csv) (1.828 respuestas, 57 variables).
- **Multiselección**: [`data/encuesta_wigar_multiselect.csv`](data/encuesta_wigar_multiselect.csv).
- **Instituciones de formación 2025 (agregado)**: [`data/instituciones_formacion_2025.csv`](data/instituciones_formacion_2025.csv).
- **Diccionario**: [`data/diccionario.csv`](data/diccionario.csv) y [`docs/codebook.md`](docs/codebook.md).
- **Calidad**: [`qa/reporte_calidad.md`](qa/reporte_calidad.md).
- **Metodología**: [`docs/metodologia.md`](docs/metodologia.md).
- **Privacidad**: [`docs/privacidad.md`](docs/privacidad.md).
- **Sitio**: `https://pachidragon.github.io/analisis-encuesta/`
  - **Tablero**: informe guiado por 5 temas (Salarios, Paridad de género, Condiciones de trabajo, Roles, Comunidad y publicación) + **Quiero verlo todo** + bloques 07 Caracterización Socio-Demográfica y 08 Formación. Selector global de año. Salarios con dólar oficial.
  - **Datasets**: descargas, composición de la muestra, **Calidad del dato**, cobertura salarial y tipos de cambio.

> Estado: `v0.6.1`, en pruebas internas. Todavía no se publicó en GitHub.

## Qué contiene

| Ola | Respuestas | Nota |
|---|---:|---|
| 2022a | 54 | n chico, sin edad ni área cerrada. Contexto, no tendencia. |
| 2022b | 434 | 228 completas, 205 parciales, 71 vacías. Varias preguntas codificadas sin etiqueta. |
| 2023 | 229 | estructura sólida. |
| 2024 | 610 | incluye 134 personas que no trabajan en la industria. |
| 2025 | 501 | incluye 83 que no trabajan y 45 que trabajaron en los últimos 6 meses. |

## Variables principales

- Perfil: edad, grupo etario, género, provincia, nivel educativo, estado de la formación de grado en videojuegos, tipo de institución de formación, personas a cargo.
- Trabajo: relación de trabajo, jornada, presencialidad, área principal, seniority, años de experiencia y antigüedad.
- Salario: moneda, fuente, USD/hora con dólar oficial, flags de calidad.
- Condiciones de trabajo: pluriempleo, actividad y origen de la empresa, tipo de contrato, conformidad contractual, tipo de aporte, aportes jubilatorios, jornada, derechos laborales, violencia, conciliación y protocolo de género.
- Paridad de género: brecha, violencia, horas extras, acciones de género, equidad, protocolo y liderazgo.
- Trabajo y comunidad: liderazgo, tipo de contrato, multiempleo, conciliación, protocolo de género, comunidad, game jams, juegos publicados e ingresos.

El detalle completo está en el [codebook](docs/codebook.md).

## Cómo se construyó

1. Los cinco CSV originales se leen sin modificarlos.
2. Se normalizan categorías y se homologan entre olas.
3. El salario se convierte a USD/hora con el promedio del período de cada ola:
   - dólar oficial (BCRA, vía argentinadatos),
   - EUR/USD (BCE, vía Frankfurter), solo para salarios en euros.
4. Se eliminan texto libre y cuasi-identificadores.
5. Se generan dataset, diccionario, schema, provenance, QA y sitio.

No se imputan salarios. Los valores dudosos se marcan con `salary_flag` y se excluyen de las columnas `*_clean`.

## Reproducir

Requiere Python 3.10+ y cero dependencias externas.

```bash
python scripts/fetch_fx.py      # descarga tipos de cambio (necesita red)
python -m etl.run_all           # genera data/ y qa/
python -m unittest discover -s tests -v
python scripts/build_site.py    # genera docs/
```

La versión vive en `etl/__init__.py` (`__version__`) y la consumen el ETL, el sitio, `pyproject.toml` y `CITATION.cff`; un test verifica que coincidan. Para lint: `python -m ruff check .`.

> El repositorio público **no incluye `bases de datos/`** por privacidad. El ETL se publica para transparencia, pero para correrlo desde cero hacen falta los CSV crudos, que no se distribuyen. El dataset publicado en `data/` se puede usar directamente sin correr el ETL.

## Privacidad

La encuesta se aplicó de forma anónima. Para la publicación se removieron:

- nombre de empresa, localidad, rol en texto libre, comentarios y cualquier respuesta abierta;
- IDs originales de formulario y timestamps exactos;
- campos que permiten reidentificar a una persona en una industria chica.

El `resp_id` es un consecutivo por ola y no es reversible. Ver [`docs/privacidad.md`](docs/privacidad.md).

## Licencias

- **Datos**: [CC BY 4.0](LICENSE). Se puede usar, compartir y adaptar con atribución.
- **Código**: [MIT](LICENSE-CODE).

Atribución sugerida:

> Encuesta WIGAR (2026). Encuesta a Trabajadores de la Industria de Videojuegos de Argentina, 2022-2025. CC BY 4.0.

## Cómo citar

Ver [`CITATION.cff`](CITATION.cff).

## Estructura

```
bases de datos/   # crudo, no se publica
mapeo/            # crosswalk de columnas
etl/              # ETL
data/             # dataset público
qa/               # reporte de calidad
docs/             # documentación y sitio
scripts/          # utilidades
tests/            # tests
```

## Estado y pendientes

- [x] ETL de las cinco olas.
- [x] Salario USD/hora con dólar oficial.
- [x] Diccionario, QA y sitio local.
- [x] Variables nuevas v0.2: liderazgo, contrato, multiempleo, conciliación, protocolo, comunidad y publicación.
- [x] Fix de clasificación de registro 2024.
- [x] Navegación guiada por temas y selector de año.
- [x] Tests de esquema y privacidad.
- [ ] Revisión manual de 20-30 salarios de 2024/2025.
- [ ] Publicación en GitHub y GitHub Pages.
- [ ] DOI en Zenodo.

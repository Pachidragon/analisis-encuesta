# Metodología

## Fuente

Cinco exportaciones de Google Forms de la Encuesta a Trabajadores de la Industria de Videojuegos de Argentina:

| Ola | Archivo | Respuestas |
|---|---|---:|
| 2022a | Ene-May 2022 | 54 |
| 2022b | Jun-Dic 2022 | 434 |
| 2023 | Ene-Jun 2023 | 229 |
| 2024 | 2024 | 610 |
| 2025 | 2025 | 501 |

Los archivos originales no se modifican. El ETL los lee con `utf-8-sig` y usa las posiciones de columna documentadas en `mapeo/crosswalk_completo.csv` y `etl/config.py`.

## Flujo

1. **Carga**: se leen los cinco CSV y se identifican por nombre de archivo.
2. **Normalización**: se homologan género, provincia, educación, relación de trabajo, jornada, presencialidad, área, seniority, registro, moneda, conformidad, equidad y obra social.
3. **Multiselección**: áreas, motivos de violencia y beneficios se pasan a tabla larga `(resp_id, ola, variable, opcion)`.
4. **Salario**: se calcula USD/hora con dos tipos de cambio.
5. **Anonimización**: se eliminan texto libre y cuasi-identificadores.
6. **Salidas**: wide, long, diccionario, schema, provenance y QA.

## Salario

La pregunta de salario no es idéntica entre olas:

| Ola | Dato original | Unidad | Cálculo |
|---|---|---|---|
| 2022a | neto mensual (o bruto si falta el neto) | ARS/mes | / 160 h (full time) u 80 h (part time) / FX |
| 2022b | neto por hora | ARS/hora | / FX |
| 2023 | neto por hora | ARS/hora | / FX |
| 2024 | texto libre | moneda y período declarados | normaliza a hora / FX |
| 2025 | texto libre + columna normalizada por el equipo | moneda y período declarados | normaliza a hora / FX; usa la columna del equipo como respaldo |

- Si 2022a no declara jornada, se asumen 160 h y se marca `salary_hours_assumed = true`.
- Si el texto de 2024/2025 indica un período mensual o diario, se pasa a hora y se marca `salary_hours_assumed = true`.

- **Dólar oficial**: promedio del período de la ola, venta, serie de BCRA publicada por `argentinadatos`. Es el único tipo de cambio usado para salarios.
- **EUR/USD**: promedio del período, referencia del BCE vía Frankfurter. Solo se usa para salarios declarados en euros.
- El período se calcula con los timestamps reales de cada ola, no con el nombre del archivo.
- Los nombres de archivo refieren a la edición de la encuesta; las fechas reales de respuesta pueden caer en otro rango (por ejemplo, la edición 2023 se respondió en agosto-septiembre de 2023). Por eso se usa la fecha de respuesta.
- Los promedios y las fuentes están en `data/tipo_cambio.csv`; la serie diaria, en `data/tipo_cambio_diario.csv`.

### Reglas del parser

- Si el texto trae moneda explícita (`USD`, `USDT`, `U$`, `ARS`, `$`, `EUR`, `euro`), se usa esa.
- Si no trae moneda, se usa como pista la moneda principal declarada en la ola.
- Si tampoco hay pista, se usa la magnitud: menos de 500 se asume USD/hora; 500 o más, ARS/hora.
- Se aceptan formatos `5.227,475`, `2.200.000`, `6,25`, `6.25`, `usd10,00`.
- Montos en CAD u otras monedas sin conversión quedan como `moneda_no_soportada`.
- Cripto sin monto en USD queda como `crypto_sin_monto`.

### Outliers

No se imputa ni se borra. Se marca `salary_flag = outlier` si el valor en USD/hora queda fuera de:

- 2022a: 0,5 a 200
- 2022b y 2023: 0,5 a 100
- 2024 y 2025: 0,5 a 300

La columna `salary_usd_hour_clean_oficial` solo contiene valores `ok`. Todos los salarios se calculan con dólar oficial.

## Homologaciones

- **Género**: mujer cis, mujer trans, varón cis, varón trans, no binario, prefiere no decir, otro. Se conserva el valor original en `genero`.
- **Edad**: bandas <25, 25-29, 30-34, 35-39, 40-44, 45+.
- **Provincia**: CABA, Buenos Aires, Córdoba, etc.; exterior.
- **Educación**: nivel y estado por separado. 2025 usa una opción combinada terciario/universitario.
- **Tipo de institución de formación** (2025): pública, privada, mixta o no aplica.
- **Vía de aprendizaje** (2025, multiselección): carrera de grado en videojuegos, carrera de grado fuera de videojuegos, cursos con certificado, talleres o cursos cortos, autodidacta, experiencias colaborativas y capacitaciones en el trabajo.
- **Instituciones de formación** (2025): se agregan menciones por institución en `data/instituciones_formacion_2025.csv`, sin vínculo a `resp_id`. La institución por respuesta no se publica en microdatos.
- **Condiciones de trabajo (2025)**: actividad de la empresa/institución/cliente (`actividad_empresa_h`), origen (`nacional`, `extranjero`, `mixto`, `publico`), tipo de aporte (`monotributo`, `autonomo`, `caja_provincial`, `ninguna`), aportes jubilatorios (`si`/`no`), horas extras (`si`/`no`) y conformidad con la condición contractual (escala 1-5).
- **Acciones de género (2025, multiselección)**: ninguna, cursos y charlas, inclusión de personajes de género diverso, protocolos y ética interna, perspectiva de género en la temática, eventos de reconocimiento y recursos para procesos de transición.
- **Sentido de comunidad (2025)**: la respuesta abierta breve se categoriza en apoyo, colaboración, pertenencia, redes, aprendizaje, crítica, Ns/Nc y otro; el texto original no se publica.
- **Relación de trabajo**: dependencia, freelance, mixto, pasantía, práctica, otro, no aplica.
- **Jornada**: full time, part time, mixto.
- **Presencialidad**: remoto, híbrido, presencial, no aplica.
- **Área**: desarrollo, arte, game design, management, sonido, QA, enseñanza, marketing, RRHH, esports, streaming, letras, otro.
- **Seniority**: trainee/pasante, junior, semi senior, senior, lead/principal, dirección, no aplica, otro.
- **Registro**: registrado, parcial, no registrado, no sabe, no aplica.
- **Conformidad con el sueldo**: escala 1-5. En 2023 se convirtieron las etiquetas.
- **Equidad salarial**: sí, no, no sabe, no aplica.
- **Obra social**: sí, parcial, no, no sabe, no aplica. 2025 combina obra social y prepaga.

### Variables nuevas de v0.2

- **Liderazgo** (2025): no, líder/coordinador, manager/director, dirección.
- **Liderazgo por género** (2023-2025): varones, mujeres, otras identidades, balanceado, no sabe, no aplica. 2022b está codificado sin etiquetas.
- **Tipo de contrato** (2025): sin contrato, indeterminado, por proyecto, plazo fijo.
- **Multiempleo** (2025): tiene uno o más de un trabajo.
- **Conciliación** (2025): le resulta difícil o no conciliar trabajo y vida personal.
- **Protocolo de género** (2023-2025): sí, no, no sabe.
- **Comunidad, game jams, juegos publicados e ingresos por publicación** (2025).

En 2024 se corrigió un bug de clasificación: las respuestas “NO, No tengo trabajo registrado” contenían la palabra “registrado” y se estaban tomando como registradas. Ahora 2024 queda 39,5% registrado, 32,1% parcial y 28,4% no registrado.

## Limitaciones

1. **Muestra 2025**: la encuesta fue respondida por 501 personas. La muestra de análisis de los bloques Caracterización Socio-Demográfica y Formación y de los nuevos gráficos 2025 de los demás temas (2026-12-16) es de 418: 373 trabajando activamente en el sector y 45 con hasta seis meses desempleadas. Es una muestra no probabilística y por conveniencia; no se usa para inferencia poblacional.
2. **2022b** tiene 33 encabezados vacíos y 8 preguntas codificadas sin etiqueta. No se infieren etiquetas: género, provincia, educación, seniority y moneda quedan vacíos.
3. **2022b** tiene 228 respuestas completas, 205 parciales y 71 vacías. Los porcentajes sobre 434 subestiman la base real.
4. **2022b y 2023** tienen una proporción alta de salarios fuera de rango: parte de las respuestas cargó el sueldo mensual en el campo por hora. Se marcan como `outlier`.
5. **2022a** tiene n=54 y no pregunta edad ni área cerrada. No se incluye en el Tablero/visores generales por la cantidad de respuestas; se conserva en Datasets como contexto, no como punto de tendencia.
6. **2024 y 2025** incluyen personas que no trabajan en la industria. Filtrar por `trabaja_industria` o `situacion_laboral` antes de calcular porcentajes.
7. **Salario**: la conversión a USD usa dólar oficial. Desde v0.3 se dejó de calcular MEP; eso puede subestimar el valor para quienes cobran en moneda extranjera.
8. **Multiselección**: las áreas y beneficios se detectan por texto en 2023-2024; puede haber falsos negativos en opciones escritas de forma atípica.
9. **Texto libre**: no se publica. Eso impide análisis cualitativos con este dataset.

## Reproducibilidad

```bash
python scripts/fetch_fx.py
python -m etl.run_all
python -m unittest discover -s tests -v
python scripts/build_site.py
python scripts/checksums.py
```

`data/provenance.json` guarda los hashes SHA256 de los CSV crudos y de las salidas.

# Textos del Tablero

Un solo archivo para editar a mano el texto del Tablero.

Cómo funciona:

- Cada bloque empieza con una línea `### tNNN` (la clave, no la toques).
- La línea siguiente es el texto publicado y empieza con `tag NNN ·`.
- Cuando terminás de revisar un texto, borrá el prefijo completo `tag NNN ·` (la palabra, el número y el punto medio). El texto queda igual y el chip desaparece del sitio.
- Podés dejar instrucciones entre `[ ]` dentro del texto; se ven en el sitio hasta que las procesemos.
- Se permite HTML simple (`<a>`, `<strong>`, `<em>`).
- Las llaves `{...}` son valores que pone el sitio automáticamente: no las borres.
- Después de editar, corré `python scripts/build_site.py`.

---

## Portada

### t001
Este es un proyecto de análisis de datos sobre lo recolectado en la Encuesta a trabajadores en Argentina realizada por Women in Games Argentina. El mismo está en desarrollo y puede contener errores. Está realizado con herramientas de IA con el fin de experimentar visualizaciones de datos de manera más accesible. Cualquier sugerencia respecto al desarrollo puede ser enviada a <a href="mailto:mpazrozen@gmail.com">mpazrozen@gmail.com</a>. Respecto a la encuesta, podés buscar más info en <a href="https://linktr.ee/womeningamesar" target="_blank" rel="noopener">linktr.ee/womeningamesar</a> o escribir a <a href="mailto:womeningamesar@gmail.com">womeningamesar@gmail.com</a>.

### t002
Tablero de visualización · v{version}

### t003
Encuesta a trabajadores de videojuegos en <span class="hl">Argentina</span>

### t004


### t005
¿Cuál es el objetivo?

### t006
Esta iniciativa tiene como misión conocer más sobre la realidad que se vive en el ámbito laboral de la industria de los videojuegos en Argentina, incluyendo las condiciones de trabajo, las oportunidades en el sector, las áreas con mayor ocupación y las escalas salariales, entre otras variables.

### t007
La encuesta es <strong>100% anónima</strong>. Esto implica que no se recopilan datos personales de quienes responden. Queremos que todas las personas se sientan seguras para contestar.

### t008
En esta página se muestran tableros elaborados a partir de las bases de datos. Podés encontrar informes detallados en <a href="https://sites.google.com/view/trabajadoresenvjargentina/informes" target="_blank" rel="noopener">la página de informes</a>.

### t009
¿Sobre qué tema querés explorar?

### t010


### t011
 Salarios

### t012
¿Cuánto se cobra en la industria? ¿Cambia por rol y por seniority?

### t013


### t014
Paridad de género

### t015
¿Hay brecha de genero en la industria? ¿Donde se da la misma? 

### t016


### t017
Condiciones de trabajo

### t018
Pluriempleo, empresa, contratación, derechos laborales, violencia, conciliación y protocolos.

### t019


### t020
Roles

### t021
¿En qué areas se trabajan en los videojueos? ¿Hay pluriempleo?

### t022


### t023
Comunidad y publicación

### t024
¿Cuantas personas estan en una comunidad? ¿Cuantas ya publicaron un juego?

### t025


### t029
Quiero verlo todo

### t030
Para navegar libre y curiosamente sobre todos los graficos.

### t031


### t032
Más allá de los datos

### t033


### t034
 Informes sobre las encuestas

### t035
Para mirar en profundidad de la mano de nuestras profesionales.

### t036
5 informes disponibles

### t037
Notas del parche

### t038
Un podcast de la comunidad sobre la encuesta.

### t039
3 episodios disponibles en YouTube

## Controles

### t040
Año seleccionado

### t041
Sin datos relevados

### t042
No hay datos relevados para {year} en esta variable.

## Salarios

### t050
Tema 01

### t051
Salarios

### t052
Cuánto se gana y cómo varía por seniority, modalidad, área y tipo de contrato.<br>Si querés saber cuánto cobra cada rol, te recomendamos revisar el tema <a href="#roles">Roles</a>.

### t056
Distribución salarial — {year} 

### t057
 Salario por seniority — {year}

### t058
 Modalidad por seniority — {year}

### t059
Salario por tipo de contrato — {year}

### t060
 Salario mediano por año

### t061
La mediana es el salario que queda justo en el medio: la mitad de las personas cobra menos y la otra mitad cobra más.

### t062
Cada barra resume los salarios limpios de ese año: P10 es el salario por debajo del cual está el 10% que menos cobra, P50 es la mediana y P90 es el salario que solo supera el 10% que más cobra.

### t063
Cada barra es la mediana de los salarios limpios de ese seniority en el año elegido. La mediana es el valor del medio: la mitad cobra menos y la otra mitad cobra más.

### t064
 Cómo se reparte la modalidad de trabajo (remoto, híbrido o presencial) dentro de cada seniority. Cada barra suma 100%.

### t065
Dato disponible solo en la encuesta de 2025.



### t066
A tener en cuenta: No se inventan ni completan salarios faltantes: si una respuesta no trae un salario válido, queda vacía y no se estima. Los valores fuera de rango se marcan y se excluyen de las columnas limpias. 2022b y 2023 tienen cobertura baja y muchos valores atípicos (outliers); leer con cautela.

## Paridad de género

### t070
 Tema 02

### t071
 Paridad de género

### t072
 Brecha salarial, violencia, horas extras, acciones de género, percepción de equidad, protocolo y liderazgo.

### t077
Brecha salarial por seniority — {year}

### t078
Violencia laboral por género — {year}

### t079
Percepción de falta de equidad — {year}

### t080
Puestos de liderazgo — {year}

### t081
 Violencia por género por año

### t082
 Mediana de mujeres y varones por seniority. La mediana es el salario del medio: si ordenás todos los salarios de un grupo de menor a mayor, la mitad queda por debajo y la mitad por encima. La brecha es cruda: compara esas medianas sin ajustar por área, jornada ni antigüedad.

### t083
 % que sufrió o presenció violencia laboral.

### t084
% que percibe falta de equidad salarial.

### t085
 Distribución de quién ocupa los puestos de liderazgo.

### t086
tag 086 · Serie 2023-2025. La pregunta cambió y no se lee como tendencia pura: en 2023 se preguntaba por situaciones de violencia laboral (agresión física, acoso sexual, acoso psicológico) con opción de marcar varios motivos; en 2024, por la experiencia trabajando en videojuegos, solo sí/no; en 2025 se mantuvo esa pregunta general y se agregaron siete preguntas sobre el puesto actual y el último año. Por eso parte del cambio puede deberse al instrumento y no solo a un cambio real.

### t087
tag 087 · Brecha cruda, sin ajustar por área, jornada, antigüedad ni tipo de contrato. En seniority con pocos casos (sobre todo Lead) la mediana puede moverse mucho: mirá la brecha como una señal para seguir explorando, no como una medida exacta de discriminación.

## Clima laboral

### t090
tag 090 · Tema 03

### t091
tag 091 · Condiciones de trabajo

### t092
tag 092 · Pluriempleo, perfil de la empresa, contratación, derechos laborales, violencia, conciliación y protocolo de género.

### t095
 Conformidad con el sueldo — {year} 

### t096
 Motivos de violencia — {year}

### t097
Existencia de protocolo de género — {year}

### t098
 Conciliación trabajo / vida — {year}

### t099
 Conformidad media con el sueldo por año

### t100
Escala de 1 a 5: 1 significa muy disconforme con el sueldo y 5, muy conforme. Cada barra muestra cómo se reparte el total de respuestas entre esos cinco valores.

### t101
Motivos seleccionados. La encuesta permite selección multiple.

### t102
Responde a la pregunta ¿La empresa tiene protocolo de género?

### t103
Presente en la encuesta a partir del 2025

### t104
tag 104 · Serie completa 2022b-2025; el año elegido se resalta.

### t105


## Roles

### t110
 Tema 04

### t111
 Roles

### t112
 Áreas de trabajo, salario por área y multiempleo.

### t113
 Área principal — {year}

### t114
 Salario por área — {year}

### t115
 Multiempleo — {year}

### t116
 Participación de las principales áreas

### t117
Área principal declarada. 

### t118
Cada barra es la mediana del salario limpio de esa área: el valor que queda en el medio cuando ordenás los salarios de menor a mayor. La mitad cobra menos y la mitad cobra más. Solo se muestran áreas con al menos 5 salarios válidos.

### t119


### t120
tag 120 · Serie 2023-2025; el año elegido se resalta.

### t121
Elegí un área en el selector para ver cómo cambió su salario mediano año a año. Solo se grafican los años con al menos 5 salarios válidos.

### t122
Evolución del salario por área — {area}

### t123
Elegí un área

## Comunidad y publicación

### t130
Tema 05

### t131
 Comunidad y publicación

### t132
Participación en comunidades, sentidos asociados, game jams, juegos publicados e ingresos. Solo 2025.

### t133
Es parte de una comunidad

### t134
Participó en game jams

### t135
Trabajó en juegos publicados

### t136
Obtuvo ingresos

### t138
tag 138 · Game jams — 2025

### t139
tag 139 · Juegos publicados — 2025

### t140
tag 140 · Ingresos por publicación de videojuegos independientes — 2025

### t142
Participación en game jams durante 2025.

### t143
Participación en el desarrollo de juegos publicados.

### t144
 Ingresos económicos por publicación independiente.

### t145
Esta sección se empezo a recolectar en la encuesta a partir del 2025

### t146
Comunidad y game jams — 2025

### t147
Industria y juegos publicados — 2025

### t148
Comunidad e ingresos — 2025

### t149
Entre quienes forman parte de una comunidad, proporción que participó en al menos una game jam en 2025.

### t150
Entre quienes trabajan en la industria, proporción que participó en el desarrollo de al menos un juego publicado.

### t151
Distribución de los ingresos por publicación según se forme parte o no de una comunidad. Cada barra suma 100% dentro de su grupo.

## Quiero verlo todo

### t170
tag 170 · Vista completa

### t171
 Quiero verlo todo

### t172
 Los {temas} temas completos. El selector de arriba cambia todos los gráficos a la vez.

## Notas del parche

### t180
Podcast 

### t181
Notas del parche

### t182
 Un podcast de la comunidad sobre la encuesta, con la conducción de Karen Vazquez.

### t183
Videojuegos, producción y ocio

### t184
 Industrias culturales: manija hay, faltan puertas

### t185
 Formación de profesionales y exportación de talento

### t186
 Ver la playlist completa en YouTube →

## Pie de página

### t190
tag 190 · v{version} · Datos CC BY 4.0 · Código MIT · <a href="{repo}">Repositorio</a><br>Desarrollado por Paz Rozen. Se han utilizado modelos de IA para el desarrollo; podés consultar su uso <a href="modelos.html">aquí</a>.

### t191
tag 191 · <a href="decisiones.html">Decisiones</a> · <a href="modelos.html">Modelos</a> · <a href="glosario.html">Glosario</a>

## Caracterización Socio-Demográfica

### t200
tag 200 · Bloque 07

### t201
tag 201 · Caracterización Socio-Demográfica

### t202
tag 202 · Perfil de las {n} personas que integran la muestra de 2025: {n_trabaja} trabajando activamente en el sector y {n_reciente} con hasta seis meses desempleadas.

### t203
tag 203 · Participación por género

### t204
tag 204 · Edad

### t205
tag 205 · Jurisdicción de residencia

### t206
tag 206 · Máximo nivel educativo

### t207
tag 207 · Forma de trabajo

### t208
tag 208 · Distribución de género de la muestra 2025 (n={n}).

### t209
tag 209 · Distribución por grupo etario. Edad mediana: {mediana} años.

### t210
tag 210 · Provincia o jurisdicción de residencia declarada.

### t211
tag 211 · Máximo nivel educativo alcanzado.

### t212
tag 212 · Modalidad del trabajo principal: remoto, híbrido o presencial.

### t213
tag 213 · Muestra 2025 no probabilística y por conveniencia: {n} respuestas seleccionadas de {total_2025} ({n_trabaja} trabajando activamente en el sector y {n_reciente} con hasta seis meses desempleadas). Los porcentajes se calculan sobre respuestas válidas.

### t214
tag 214 · ¿Qué caracteristicas tienen las personas que contestaron la encuesta?

## Formación

### t215
tag 215 · Bloque 08

### t216
tag 216 · Formación

### t217
tag 217 · Vías de aprendizaje, formación de grado en videojuegos, tipo de institución e instituciones declaradas por la muestra 2025 (n={n}).

### t218
tag 218 · ¿Donde estudian?

### t219
tag 219 · La vía de aprendizaje

### t220
tag 220 · Formación de grado en videojuegos por género

### t221
tag 221 · Tipo de formación

### t222
tag 222 · ¿Dónde estudian? Listado de instituciones

### t223
tag 223 · Selección múltiple: porcentaje de la muestra 2025 (n={n}) que declaró cada vía de aprendizaje.

### t224
tag 224 · Distribución porcentual de la formación de grado alcanzada en videojuegos dentro de cada género. Cada barra suma 100% (muestra 2025, n={n}).

### t225
tag 225 · Entre quienes declararon institución de formación (n={n}); se excluye “No aplica”.

### t226
tag 226 · Instituciones con 5 o más menciones en la muestra 2025 (n={n}). Selección múltiple: una persona puede haber mencionado más de una institución.

### t227
tag 227 · Datos disponibles solo en la encuesta 2025. La muestra es no probabilística y por conveniencia ({n} personas).

## Condiciones de trabajo (nuevos gráficos)

### t228
tag 228 · Pluriempleo — 2025

### t229
tag 229 · Actividad de la empresa

### t230
tag 230 · Origen de la empresa

### t231
tag 231 · Tipo de contrato de trabajo

### t232
tag 232 · Conformidad con la condición contractual

### t233
tag 233 · Tipo de aporte según situación contractual

### t234
tag 234 · Aportes jubilatorios

### t235
tag 235 · Duración de la jornada de trabajo

### t236
tag 236 · Derechos laborales — 2025

### t237
tag 237 · Porcentaje de la muestra 2025 (n={n}) que declaró recibir cada derecho o beneficio laboral. Selección múltiple.

### t238
tag 238 · Porcentaje sobre la muestra 2025 (n={n}).

### t239
tag 239 · Actividad declarada de la empresa, institución o cliente principal.

### t240
tag 240 · Origen declarado de la empresa, institución o cliente principal.

### t241
tag 241 · Tipo de contrato firmado por el trabajo principal vinculado a videojuegos.

### t242
tag 242 · Escala de 1 a 5: 1 = muy disconforme con la condición contractual; 5 = muy conforme.

### t243
tag 243 · Tipo de aporte que paga por el trabajo principal.

### t244
tag 244 · ¿Realiza o le realizan aportes jubilatorios por el trabajo principal?

### t245
tag 245 · Duración de la jornada del trabajo principal.

### t246
tag 246 · Trabajo en videojuegos y perfil de la empresa, institución o cliente

### t247
tag 247 · Realización de horas extras por género — 2025

### t248
tag 248 · Acciones en los últimos 12 meses por género — 2025

### t249
tag 249 · Porcentaje dentro de cada género que declaró realizar horas extras habitualmente (muestra 2025, n={n}).

### t250
tag 250 · Porcentaje dentro de cada género que declaró cada acción en la empresa en los últimos 12 meses. Selección múltiple (muestra 2025, n={n}).

### t251
tag 251 · Distribución de género por área — 2025

### t252
tag 252 · Seleccioná hasta 3 áreas. Distribución porcentual de género dentro de cada área seleccionada (muestra 2025, n={n}).

### t253
tag 253 · Áreas (hasta 3)

### t254
tag 254 · Antigüedad en la industria

### t255
tag 255 · Nivel de experiencia

### t256
tag 256 · Distribución por años de antigüedad en la industria (muestra 2025, n={n}).

### t257
tag 257 · Distribución por nivel de experiencia declarado (muestra 2025, n={n}).

### t258
tag 258 · Moneda principal de cobro — 2025

### t259
tag 259 · Distribución de la moneda principal declarada para el cobro (muestra 2025, n={n} con dato).

### t260
tag 260 · Sentidos asociados a la idea de comunidad — 2025

### t261
tag 261 · Categorías temáticas construidas a partir de la respuesta de una palabra o frase breve (muestra 2025, n={n}).

## Explorador

### t300
tag 300 · Explorador

### t301
tag 301 · Explorador de variables

### t302
tag 302 · Elegí una variable para las filas y otra para las columnas y mirá cómo se cruzan las respuestas del año seleccionado. Sirve para explorar relaciones; no reemplaza a los gráficos del informe.

### t303
tag 303 · Eje Y (filas)

### t304
tag 304 · Eje X (columnas)

### t305
tag 305 · Invertir ejes

### t306
tag 306 · Métrica

### t308
tag 308 · % por fila

### t309
tag 309 · % por columna

### t310
tag 310 · Solo quienes trabajan en la industria

### t311
tag 311 · Restablecer

### t313
tag 313 · Combinaciones sugeridas

### t314
tag 314 · Año {year} · n válido: {n} · {filtro}

### t315
tag 315 · Las celdas con menos de 5 casos se muestran en gris tenue y con *.

### t317
tag 317 · No hay casos para esta combinación en {year}.

### t318
tag 318 · No se pudo cargar la tabla. Recargá la página.

### t319
tag 319 · Cargando tabla…

### t320
tag 320 · Y ↓ / X →

### t321
tag 321 · Total

### t322
tag 322 · Abrir el explorador en una pestaña nueva →

### t323
tag 323 · 🚧 Sitio en desarrollo · Versión de prueba, puede contener errores


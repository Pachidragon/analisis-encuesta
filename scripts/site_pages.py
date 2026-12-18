# -*- coding: utf-8 -*-
"""Landing, p?ginas de Datasets/Codebook y armado del Tablero."""
from __future__ import annotations

import json
import statistics
from pathlib import Path

from etl import config
from scripts.site_charts import (
    bar_chart,
    esc,
    stacked_bar_chart,
    year_control,
)
from scripts.site_config import (
    INFORMES_URL,
    PODCAST_EPISODES,
    PODCAST_PLAYLIST,
    REPO_URL,
    SITE_IN_DEVELOPMENT,
    SITE_URL,
    TOPIC_IDS,
    VERSION,
    YEARS_TOPIC,
)
from scripts.site_data import (
    med,
    rows_for,
    salary_values,
    share,
)
from scripts.site_explorer import (
    EXPLORADOR_DEFAULT,
    EXPLORADOR_PRESETS,
    EXPLORADOR_VAR_KEYS,
    EXPLORADOR_VARS,
)
from scripts.site_markdown import md_to_html
from scripts.site_text import (
    plain,
    set_text_context,
    txt,
)
from scripts.site_topics import (
    build_calidad_section,
    build_caracterizacion,
    build_comunidad,
    build_condiciones,
    build_formacion,
    build_paridad,
    build_roles,
    build_salarios,
)


def topic_card(id: str, number: str, title: str, description: str, stat: str = "",
               years: list[str] | None = None, always: bool = False) -> str:
    stat_html = f'<span class="stat">{stat}</span>' if stat else ""
    years_attr = f' data-topic-years="{esc(",".join(years or []))}"' if years is not None else ""
    always_attr = ' data-topic-always="true"' if always else ""
    return (
        f'<a class="topic-card" href="#{id}"{years_attr}{always_attr}>'
        f'<span class="topic-number">{esc(number)}</span>'
        f'<h2>{title}</h2>'
        f'<p>{description}</p>'
        f'{stat_html}'
        f'<span class="arrow">Explorar →</span>'
        f'</a>'
    )


def build_global_controls() -> str:
    return (
        '<div id="global-controls" class="global-controls" role="group" aria-label="Filtros globales">'
        + year_control(YEARS_TOPIC)
        + '</div>'
    )


def build_landing(wide: list[dict]) -> str:
    rows25 = rows_for(wide, "2025")
    salary = med(salary_values(rows25))
    violence = share(rows25, "violencia", "true", ("true", "false"))
    areas = {a: sum(1 for r in rows25 if r["area_principal_h"] == a) for a in ["arte", "desarrollo"]}
    area_total = max(sum(1 for r in rows25 if r["area_principal_h"]), 1)
    community = share(rows25, "comunidad", "true", ("true", "false"))
    sen_w = salary_values(rows25, gender="mujer_cis", seniority="senior")
    sen_m = salary_values(rows25, gender="varon_cis", seniority="senior")
    gap = (statistics.median(sen_w) - statistics.median(sen_m)) / statistics.median(sen_m) * 100 if sen_w and sen_m else None
    cards = (
        topic_card("salarios", "01", txt("t011"), txt("t012"),
                   txt("t013", salary=f"{salary:.2f}") if salary else "—",
                   years=YEARS_TOPIC)
        + topic_card("paridad", "02", txt("t014"), txt("t015"),
                     txt("t016", gap=f"{gap:.0f}") if gap is not None else "—",
                     years=YEARS_TOPIC)
        + topic_card("condiciones", "03", txt("t017"), txt("t018"),
                     txt("t019", violence=f"{violence:.1f}") if violence is not None else "—",
                     years=YEARS_TOPIC)
        + topic_card("roles", "04", txt("t020"), txt("t021"),
                     txt("t022", arte=f"{100*areas['arte']/area_total:.1f}",
                         desarrollo=f"{100*areas['desarrollo']/area_total:.1f}"),
                     years=YEARS_TOPIC)
        + topic_card("comunidad", "05", txt("t023"), txt("t024"),
                     txt("t025", community=f"{community:.1f}") if community is not None else "",
                     years=["2025"])
        + topic_card("caracterizacion", "07", txt("t201"), txt("t214"), years=["2025"])
        + topic_card("formacion", "08", txt("t216"), txt("t218"), years=["2025"])
        + topic_card("todo", "06", txt("t029"), txt("t030"), txt("t031"), always=True)
    )
    resources = (
        resource_card(
            "09", txt("t034"), txt("t035"), txt("t036"),
            INFORMES_URL, "Ver informes →", external=True,
        )
        + resource_card(
            "10", txt("t037"), txt("t038"), txt("t039"),
            "podcast", "Escuchar →",
        )
    )
    edition = txt("t004")
    edition_html = f'<p class="report-edition">{edition}</p>' if edition else ""
    lead = txt("t010")
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    resources_lead = txt("t033")
    resources_lead_html = f'<p class="lead">{resources_lead}</p>' if resources_lead else ""
    explorer_html = build_explorador_teaser()
    return f'''
<section id="temas" class="landing">
  <p class="eyebrow">{txt("t002", version=VERSION)}</p>
  <h1>{txt("t003")}</h1>
  {edition_html}
  <div class="intro">
    <h2>{txt("t005")}</h2>
    <p>{txt("t006")}</p>
    <p>{txt("t007")}</p>
    <p>{txt("t008")}</p>
  </div>
  <h2 class="center">{txt("t009")}</h2>
  {lead_html}
  <div class="topic-grid">{cards}</div>
  {explorer_html}
  <h2>{txt("t032")}</h2>
  {resources_lead_html}
  <div class="resource-grid">{resources}</div>
  <div class="welcome">
    <p>{txt("t001")}</p>
  </div>
</section>
'''


def build_explorador_app() -> str:
    labels_by_key = {key: label for key, label, *_ in EXPLORADOR_VARS}
    cfg = {
        "src": "data/explorador.json",
        "fields": ["ola", "trabaja_industria"] + EXPLORADOR_VAR_KEYS,
        "default": list(EXPLORADOR_DEFAULT),
        "i18n": {
            "note": plain("t314"),
            "lowNote": plain("t315"),
            "industry": plain("t310"),
            "empty": plain("t317"),
            "error": plain("t318"),
            "loading": plain("t319"),
            "corner": plain("t320"),
            "total": plain("t321"),
        },
    }
    presets = "".join(
        f'<button type="button" class="expl-preset" '
        f'data-expl-preset-y="{esc(y)}" data-expl-preset-x="{esc(x)}">'
        f'{esc(labels_by_key[y])} × {esc(labels_by_key[x])}</button>'
        for y, x in EXPLORADOR_PRESETS
    )
    swap_label = esc(plain("t305"))
    metric_label = esc(plain("t306"))
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace("</", "<\\/")
    return f'''
<section id="explorador" class="explorador" data-explorador>
  <div class="expl-controls">
    <label class="expl-field"><span>{txt("t303")}</span><select data-expl-y></select></label>
    <button type="button" class="expl-swap" data-expl-swap aria-label="{swap_label}" title="{swap_label}">⇄</button>
    <label class="expl-field"><span>{txt("t304")}</span><select data-expl-x></select></label>
  </div>
  <div class="expl-controls expl-controls-sub">
    <div class="segmented" role="group" aria-label="{metric_label}">
      <button type="button" class="segmented-btn is-active" data-expl-metric="row"><span>{txt("t308")}</span><svg class="expl-arrow" viewBox="0 0 18 18" aria-hidden="true"><path d="M2.5 9h12M10 4.5 14.5 9 10 13.5"/></svg></button>
      <button type="button" class="segmented-btn" data-expl-metric="col"><span>{txt("t309")}</span><svg class="expl-arrow expl-arrow-down" viewBox="0 0 18 18" aria-hidden="true"><path d="M2.5 9h12M10 4.5 14.5 9 10 13.5"/></svg></button>
    </div>
    <div class="expl-actions">
      <button type="button" class="button secondary" data-expl-reset>{txt("t311")}</button>
    </div>
  </div>
  <div class="expl-presets">
    <span class="expl-presets-label">{txt("t313")}</span>
    {presets}
  </div>
  <div class="table-wrap expl-table-wrap" data-expl-table aria-live="polite">
    <p class="muted expl-status">{plain("t319")}</p>
  </div>
  <p class="muted expl-note" data-expl-note></p>
  <script type="application/json" id="explorador-config">{cfg_json}</script>
</section>
'''


def build_explorador_teaser() -> str:
    return f'''
<section id="explorador" class="explorador-teaser">
  <p class="eyebrow">{txt("t300")}</p>
  <h2>{txt("t301")}</h2>
  <p class="lead">{txt("t302")}</p>
  <p class="expl-teaser-action">
    <a class="button" href="explorador.html" target="_blank" rel="noopener">{txt("t322")}</a>
  </p>
</section>
'''


def build_explorador_page() -> str:
    content = (
        build_global_controls()
        + '<div class="explorador-head">'
        + '<a href="index.html#temas" class="back-link">← Volver al tablero</a>'
        + f'<p class="eyebrow">{txt("t300")}</p>'
        + f'<h1>{txt("t301")}</h1>'
        + f'<p class="lead">{txt("t302")}</p>'
        + '</div>'
        + build_explorador_app()
    )
    return page("Explorador de variables", content, "",
                ["assets/explorador-data.js", "assets/explorador.js"],
                path="explorador.html")


def build_todo_bar() -> str:
    return f'''
<section id="todo-bar" class="todo-bar" data-title="Quiero verlo todo" tabindex="-1">
  <div class="topic-head">
    <a href="#temas" class="back-link">← Volver a temas</a>
  </div>
  <p class="eyebrow">{txt("t170")}</p>
  <h1>{txt("t171")}</h1>
  <p class="lead">{txt("t172", temas=len(TOPIC_IDS))}</p>
</section>
'''


def resource_card(number: str, title: str, description: str, stat: str, href: str,
                  arrow: str, external: bool = False) -> str:
    if external:
        attrs = f'href="{esc(href)}" target="_blank" rel="noopener"'
    else:
        attrs = f'href="#{esc(href)}"'
    return (
        f'<a class="topic-card resource" {attrs}>'
        f'<span class="topic-number">{esc(number)}</span>'
        f'<h2>{title}</h2>'
        f'<p>{description}</p>'
        f'<span class="stat">{stat}</span>'
        f'<span class="arrow">{arrow}</span>'
        f'</a>'
    )


def build_podcast() -> str:
    episodes = ""
    for ep in PODCAST_EPISODES:
        thumb = f"https://i.ytimg.com/vi/{ep['id']}/maxresdefault.jpg"
        fallback = f"https://i.ytimg.com/vi/{ep['id']}/mqdefault.jpg"
        episodes += (
            f'<a class="episode-card" href="{esc(ep["url"])}" target="_blank" rel="noopener">'
            f'<span class="episode-thumb">'
            f'<img src="{thumb}" alt="" loading="lazy" referrerpolicy="no-referrer" '
            f'onerror="this.onerror=null;this.src=\'{fallback}\'">'
            f'<span class="episode-play" aria-hidden="true">▶</span>'
            f'</span>'
            f'<span class="episode-body">'
            f'<span class="episode-tag">Notas del Parche #{esc(ep["number"])}</span>'
            f'<span class="episode-title">{txt(ep["text"])}</span>'
            f'<span class="episode-cta">Ver en YouTube →</span>'
            f'</span></a>'
        )
    return f'''
<section id="podcast" class="special-section podcast-section" data-title="Notas del parche" tabindex="-1">
  <div class="topic-head">
    <a href="#temas" class="back-link">← Volver a temas</a>
  </div>
  <p class="eyebrow">{txt("t180")}</p>
  <h1>{txt("t181")}</h1>
  <p class="lead">{txt("t182")}</p>
  <div class="episode-grid">{episodes}</div>
  <div class="todo-link">
    <a class="button secondary" href="{esc(PODCAST_PLAYLIST)}" target="_blank" rel="noopener">
      {txt("t186")}
    </a>
  </div>
</section>
'''


DEFAULT_DESCRIPTION = (
    "Encuesta a Trabajadores de la Industria de Videojuegos de Argentina (WIGAR): "
    "dataset anónimo, metodología, visualizaciones interactivas y reporte de calidad."
)
PAGE_DESCRIPTIONS = {
    "Tablero": (
        "Tablero interactivo sobre salarios, paridad de género, condiciones de trabajo, "
        "roles, comunidad, caracterización y formación en la industria argentina de videojuegos."
    ),
    "Datasets": (
        "Descargas del dataset anónimo de la Encuesta WIGAR, diccionario, cobertura salarial, "
        "tipos de cambio y reporte de calidad."
    ),
    "Codebook": (
        "Diccionario de variables publicadas de la Encuesta WIGAR: etiquetas, tipos, valores "
        "y años disponibles."
    ),
    "Explorador de variables": (
        "Explorador interactivo de variables de la Encuesta WIGAR para 2023, 2024 y 2025."
    ),
    "Metodología": "Metodología, universo, muestras y criterios de homologación de la Encuesta WIGAR.",
    "Privacidad": "Criterios de anonimización y privacidad del dataset público de la Encuesta WIGAR.",
    "Proceso": "Proceso de construcción, control de calidad y decisiones del dataset de la Encuesta WIGAR.",
    "Decisiones": "Registro de decisiones metodológicas y técnicas del proyecto Encuesta WIGAR.",
    "Modelos": "Registro de sesiones y modelos que participaron en la construcción de la Encuesta WIGAR.",
    "Glosario": "Glosario de términos de la Encuesta WIGAR y de la industria de videojuegos.",
}


def page(title: str, content: str, active: str = "", scripts: tuple[str, ...] | list[str] = (),
         path: str = "") -> str:
    nav = [
        ("index.html", "Tablero"),
        ("datasets.html", "Datasets"),
        ("codebook.html", "Codebook"),
        ("metodologia.html", "Metodología"),
        ("privacidad.html", "Privacidad"),
        ("proceso.html", "Proceso"),
        (REPO_URL, "GitHub"),
    ]
    links = ""
    for href, label in nav:
        is_active = active == href
        active_class = ' class="active"' if is_active else ""
        current = ' aria-current="page"' if is_active else ""
        links += f'<a href="{href}"{active_class}{current}>{esc(label)}</a>'
    extra_scripts = "".join(f'\n  <script src="{esc(src)}" defer></script>' for src in scripts)
    page_path = path or active
    canonical = SITE_URL if page_path in ("", "index.html") else SITE_URL + page_path
    description = PAGE_DESCRIPTIONS.get(title, DEFAULT_DESCRIPTION)
    robots_meta = '\n  <meta name="robots" content="noindex, nofollow">' if SITE_IN_DEVELOPMENT else ""
    dev_banner = f'\n  <div class="dev-banner">{esc(txt("t323"))}</div>' if SITE_IN_DEVELOPMENT else ""
    return f"""<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)} · Encuesta WIGAR</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="Encuesta WIGAR">
  <meta name="theme-color" content="#1b0740">
  <link rel="canonical" href="{esc(canonical)}">{robots_meta}
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_AR">
  <meta property="og:site_name" content="Encuesta WIGAR">
  <meta property="og:title" content="{esc(title)} · Encuesta WIGAR">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="{esc(title)} · Encuesta WIGAR">
  <meta name="twitter:description" content="{esc(description)}">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/style.css">
  <script>document.documentElement.classList.add('js');</script>
  <script src="assets/app.js" defer></script>{extra_scripts}
</head>
<body>{dev_banner}
  <a class="skip-link" href="#contenido">Saltar al contenido</a>
  <header class="site-header">
    <a class="brand" href="index.html">Encuesta WIGAR</a>
    <nav aria-label="Navegación principal">{links}</nav>
  </header>
  <main id="contenido" tabindex="-1">
    {content}
  </main>
  <footer>
    <p>{txt("t190", version=VERSION, repo=REPO_URL)}</p>
    <p>{txt("t191")}</p>
  </footer>
</body>
</html>
"""


def build_dashboard(wide: list[dict], long_rows: list[dict], inst_rows: list[dict]) -> str:
    set_text_context(wide)
    content = (
        build_global_controls()
        + build_landing(wide)
        + build_todo_bar()
        + build_podcast()
        + build_salarios(wide)
        + build_paridad(wide, long_rows)
        + build_condiciones(wide, long_rows)
        + build_roles(wide)
        + build_comunidad(wide)
        + build_caracterizacion(wide)
        + build_formacion(wide, long_rows, inst_rows)
    )
    return page("Tablero", content, "index.html")


# ---------------------------------------------------------------------------
# Datasets
# ---------------------------------------------------------------------------

def fmt_miles(value: int) -> str:
    return f"{value:,}".replace(",", ".")


def build_datasets(wide: list[dict], fx: list[dict], long_rows: list[dict]) -> str:
    n_vars = len(config.OUTPUT_COLUMNS)
    n_resp = len(wide)
    n_ms = len(long_rows)
    years = ["2023", "2024", "2025"]
    gender_segments = [
        ("Mujer cis", [100 * sum(1 for r in rows_for(wide, y) if r["genero_h"] == "mujer_cis") / max(sum(1 for r in rows_for(wide, y) if r["genero_h"]), 1) for y in years], "#ff2d9b"),
        ("Varón cis", [100 * sum(1 for r in rows_for(wide, y) if r["genero_h"] == "varon_cis") / max(sum(1 for r in rows_for(wide, y) if r["genero_h"]), 1) for y in years], "#b6ff2e"),
        ("No binario", [100 * sum(1 for r in rows_for(wide, y) if r["genero_h"] == "no_binario") / max(sum(1 for r in rows_for(wide, y) if r["genero_h"]), 1) for y in years], "#8b5cf6"),
        ("Trans", [100 * sum(1 for r in rows_for(wide, y) if r["genero_h"] in ("mujer_trans", "varon_trans")) / max(sum(1 for r in rows_for(wide, y) if r["genero_h"]), 1) for y in years], "#ff8ad1"),
        ("Otro / no dice", [100 * sum(1 for r in rows_for(wide, y) if r["genero_h"] in ("otro", "prefiero_no_decir")) / max(sum(1 for r in rows_for(wide, y) if r["genero_h"]), 1) for y in years], "#a78bfa"),
    ]
    seniority_segments = [
        ("Trainee", [100 * sum(1 for r in rows_for(wide, y) if r["seniority_h"] == "trainee") / max(sum(1 for r in rows_for(wide, y) if r["seniority_h"]), 1) for y in years], "#c4b5fd"),
        ("Junior", [100 * sum(1 for r in rows_for(wide, y) if r["seniority_h"] == "junior") / max(sum(1 for r in rows_for(wide, y) if r["seniority_h"]), 1) for y in years], "#a78bfa"),
        ("Semi Senior", [100 * sum(1 for r in rows_for(wide, y) if r["seniority_h"] == "semi_senior") / max(sum(1 for r in rows_for(wide, y) if r["seniority_h"]), 1) for y in years], "#b6ff2e"),
        ("Senior / Lead / Dirección", [100 * sum(1 for r in rows_for(wide, y) if r["seniority_h"] in ("senior", "lead", "direccion")) / max(sum(1 for r in rows_for(wide, y) if r["seniority_h"]), 1) for y in years], "#7c3aed"),
        ("No aplica", [100 * sum(1 for r in rows_for(wide, y) if r["seniority_h"] == "no_aplica") / max(sum(1 for r in rows_for(wide, y) if r["seniority_h"]), 1) for y in years], "#c4b5fd"),
        ("Otro", [100 * sum(1 for r in rows_for(wide, y) if r["seniority_h"] == "otro") / max(sum(1 for r in rows_for(wide, y) if r["seniority_h"]), 1) for y in years], "#a78bfa"),
    ]
    counts = [sum(1 for r in wide if r["ola"] == y) for y in config.WAVES]
    chart_n = bar_chart("Respuestas por año", config.WAVES, counts)
    chart_gender = stacked_bar_chart("Composición de género por año (2023-2025)", years, gender_segments)
    chart_seniority = stacked_bar_chart("Composición de seniority por año (2023-2025)", years, seniority_segments)
    calidad_html = build_calidad_section(wide)
    salary_rows = []
    for w in config.WAVES:
        r = [x for x in wide if x["ola"] == w]
        base = [x for x in r if x["situacion_laboral"] in ("trabaja", "trabajo_reciente")]
        clean = sum(1 for x in base if x["salary_usd_hour_clean_oficial"])
        salary_rows.append(
            f'<tr><th scope="row">{w}</th><td>{len(r)}</td><td>{len(base)}</td><td>{clean}</td>'
            f"<td>{100*clean/len(base) if base else 0:.1f}%</td></tr>" if r else ""
        )
    fx_rows = "".join(
        f'<tr><th scope="row">{esc(r["ola"])}</th>'
        f"<td>{esc(r['periodo_inicio'])} a {esc(r['periodo_fin'])}</td>"
        f"<td>{float(r['oficial_venta_prom']):.2f}</td>"
        f"<td>{float(r['eur_usd_prom']):.4f}</td></tr>"
        for r in fx
    )
    content = f"""
<section class="hero">
  <p class="eyebrow">Datasets · Dataset público · v{VERSION}</p>
  <h1>Encuesta a Trabajadores de la Industria de Videojuegos de Argentina</h1>
  <p class="lead">Cinco ediciones (2022-2025), {fmt_miles(n_resp)} respuestas anónimas, {n_vars} variables y salario comparable en USD/hora con dólar oficial.</p>
  <div class="badges">
    <span class="badge">CC BY 4.0</span><span class="badge">5 ediciones</span>
    <span class="badge">{n_vars} variables</span>
  </div>
  <div class="actions">
    <a class="button" href="data/encuesta_wigar_wide.csv">Descargar dataset</a>
    <a class="button secondary" href="codebook.html">Ver codebook</a>
  </div>
</section>
<section class="cards">
  <div class="card"><strong>{fmt_miles(n_resp)}</strong><span>respuestas</span></div>
  <div class="card"><strong>{len(config.WAVES)}</strong><span>ediciones</span></div>
  <div class="card"><strong>{n_vars}</strong><span>variables</span></div>
  <div class="card"><strong>{fmt_miles(n_ms)}</strong><span>filas multiselección</span></div>
</section>
<section>
  <h2>Descargas</h2>
  <ul class="downloads">
    <li><a href="data/encuesta_wigar_wide.csv">encuesta_wigar_wide.csv</a> — una fila por respuesta.</li>
    <li><a href="data/encuesta_wigar_multiselect.csv">encuesta_wigar_multiselect.csv</a> — áreas, violencia, beneficios, vías de aprendizaje y acciones de género.</li>
    <li><a href="data/instituciones_formacion_2025.csv">instituciones_formacion_2025.csv</a> — listado agregado de instituciones de formación 2025 (sin vínculo a respuestas).</li>
    <li><a href="data/diccionario.csv">diccionario.csv</a> — etiquetas, tipos y valores.</li>
    <li><a href="data/tipo_cambio.csv">tipo_cambio.csv</a> — tipos de cambio usados por año.</li>
    <li><a href="data/tipo_cambio_diario.csv">tipo_cambio_diario.csv</a> — serie diaria de dólar oficial y EUR/USD.</li>
    <li><a href="data/schema.json">schema.json</a> · <a href="data/provenance.json">provenance.json</a> · <a href="data/explorador.json">explorador.json</a></li>
  </ul>
</section>
<section>
  <h2>Contexto</h2>
  <div class="chart chart-wide">{chart_n}</div>
  <div class="chart chart-wide">{chart_gender}</div>
  <div class="chart chart-wide">{chart_seniority}</div>
  <p class="muted">2022b no tiene género ni seniority; 2022a se muestra en Respuestas por año pero no en el Tablero, por n=54.</p>
</section>
<section id="cobertura-salarial">
  <h2>Cobertura salarial</h2>
  <table>
    <thead><tr><th scope="col">Año</th><th scope="col">Respuestas</th><th scope="col">Base análisis</th><th scope="col">Salario limpio</th><th scope="col">Cobertura</th></tr></thead>
    <tbody>{''.join(salary_rows)}</tbody>
  </table>
  <p class="muted">La cobertura se calcula sobre la base de análisis: personas que trabajan o trabajaron en los últimos 6 meses (<code>situacion_laboral</code> en <code>trabaja</code> o <code>trabajo_reciente</code>). Las respuestas totales incluyen a quienes no trabajan en la industria. No se imputan salarios. Los valores dudosos se marcan con <code>salary_flag</code> y se excluyen de las columnas <code>*_clean</code>.</p>
</section>
{calidad_html}
<section>
  <h2>Tipos de cambio</h2>
  <table>
    <thead><tr><th scope="col">Año</th><th scope="col">Período</th><th scope="col">Oficial (ARS/USD)</th><th scope="col">EUR/USD</th></tr></thead>
    <tbody>{fx_rows}</tbody>
  </table>
  <p class="muted">El período se calcula con los timestamps reales de cada año. Fuente: BCRA (oficial) y BCE (EUR/USD). Los salarios se convierten con dólar oficial.</p>
</section>
<section class="callout">
  <h2>Antes de usar los datos</h2>
  <ul>
    <li><strong>2022a</strong> tiene n=54 y no pregunta edad ni área cerrada. No se usa en el Tablero/visores generales por la cantidad de respuestas; se conserva acá para contexto.</li>
    <li><strong>2022b</strong> tiene 228 respuestas completas, 205 parciales y 71 vacías. Género, provincia, educación, seniority y moneda no están decodificados.</li>
    <li><strong>2024 y 2025</strong> incluyen personas que no trabajan en la industria. Filtrar por <code>trabaja_industria</code>.</li>
    <li><strong>2022b y 2023</strong> tienen salarios cargados como mensuales en el campo por hora; se marcan como <code>outlier</code>.</li>
  </ul>
</section>
<section>
  <h2>Cómo citar</h2>
  <blockquote>Encuesta WIGAR (2026). Encuesta a Trabajadores de la Industria de Videojuegos de Argentina, 2022-2025. CC BY 4.0.</blockquote>
  <p>Metadatos de cita en <a href="{REPO_URL}/blob/main/CITATION.cff">CITATION.cff</a>.</p>
</section>
"""
    return page("Datasets", content, "datasets.html")


# ---------------------------------------------------------------------------
# Codebook and markdown pages
# ---------------------------------------------------------------------------

def build_codebook(dict_rows: list[dict]) -> str:
    rows = []
    for r in dict_rows:
        rows.append(
            "<tr>"
            f'<th scope="row"><code>{esc(r["variable"])}</code></th>'
            f"<td>{esc(r['etiqueta'])}</td>"
            f"<td>{esc(r['grupo'])}</td><td>{esc(r['tipo'])}</td><td>{esc(r['valores'])}</td>"
            f"<td>{esc(r['olas'])}</td><td>{esc(r['nota'])}</td>"
            "</tr>"
        )
    content = f"""
<section>
  <p class="eyebrow">Diccionario</p>
  <h1>Codebook</h1>
  <p>Una fila por variable publicada. La versión descargable está en <a href="data/diccionario.csv">diccionario.csv</a>.</p>
  <div class="table-wrap">
    <table>
      <thead><tr><th scope="col">Variable</th><th scope="col">Etiqueta</th><th scope="col">Grupo</th><th scope="col">Tipo</th><th scope="col">Valores</th><th scope="col">Años</th><th scope="col">Nota</th></tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table>
  </div>
</section>
"""
    return page("Codebook", content, "codebook.html")

def build_md_page(md_path: Path, title: str, active: str) -> str:
    content = f'<section class="prose">{md_to_html(md_path.read_text(encoding="utf-8"))}</section>'
    return page(title, content, active, path=md_path.with_suffix(".html").name)

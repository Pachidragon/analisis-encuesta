# -*- coding: utf-8 -*-
"""Genera el sitio est?tico de GitHub Pages en docs/.

Tablero guiado por temas + Datasets. La implementaci?n vive en los m?dulos
`site_*`; este archivo mantiene la API p?blica y el punto de entrada.
"""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from etl import config  # noqa: E402
from scripts.site_assets import (
    build_css,
    build_explorador_js,
    build_favicon,
    build_js,
    build_robots,
    build_sitemap,
)
from scripts.site_charts import (
    bar_chart,
    chart_block,
    chart_tag_text,
    empty_chart,
    grouped_bar_chart,
    grouped_h_bar_chart,
    h_bar_chart,
    kpi,
    kpis,
    method_note,
    pie_chart,
    series_bar_chart,
    stacked_bar_chart,
    stacked_h_bar_chart,
    topic_section,
    year_control,
    year_panels,
)
from scripts.site_config import (
    ACCIONES_LABELS,
    ACCIONES_ORDER,
    ACTIVITY_LABELS,
    ACTIVITY_ORDER,
    AGE_LABELS,
    AGE_ORDER,
    APORTE_LABELS,
    APORTE_ORDER,
    AREA_LABELS,
    AREA_ORDER,
    CONTRACT_LABELS,
    CONTRACT_ORDER,
    DEFAULT_YEAR,
    EDUCATION_LABELS,
    EDUCATION_ORDER,
    ESTADO_FORMACION_LABELS,
    ESTADO_FORMACION_ORDER,
    GAMEJAM_LABELS,
    GAMEJAM_ORDER,
    GENDER_GROUP_COLORS,
    GENDER_GROUP_LABELS,
    GENDER_GROUP_ORDER,
    GENDER_LABELS,
    GENDER_ORDER,
    INCOME_LABELS,
    INCOME_ORDER,
    INFORMES_URL,
    LABOR_RIGHTS_LABELS,
    LABOR_RIGHTS_ORDER,
    LEADERSHIP_LABELS,
    LEADERSHIP_ORDER,
    MODALITY_LABELS,
    MODALITY_ORDER,
    MONEDA_LABELS,
    MONEDA_ORDER,
    MOTIVE_LABELS,
    ORIGIN_LABELS,
    ORIGIN_ORDER,
    PODCAST_EPISODES,
    PODCAST_PLAYLIST,
    PROTOCOL_LABELS,
    PROTOCOL_ORDER,
    PUBLISHED_LABELS,
    PUBLISHED_ORDER,
    REPO_URL,
    SENIORITY_LABELS,
    SENIORITY_ORDER,
    SENTIDO_LABELS,
    SENTIDO_ORDER,
    SITE_URL,
    TIPO_INSTITUCION_LABELS,
    TIPO_INSTITUCION_ORDER,
    TOPIC_IDS,
    VERSION,
    VIA_APRENDIZAJE_LABELS,
    YEARS_CALIDAD,
    YEARS_COMUNIDAD,
    YEARS_SERIES,
    YEARS_SERIES_PARIDAD,
    YEARS_TOPIC,
)
from scripts.site_data import (
    agg_median,
    distribution,
    esc,
    gender_group,
    med,
    muestra_2025,
    pct,
    q,
    read_csv,
    rows_for,
    salary_values,
    share,
    violence_share_gender,
)
from scripts.site_explorer import (
    EXPLORADOR_DEFAULT,
    EXPLORADOR_GROUPS,
    EXPLORADOR_PRESETS,
    EXPLORADOR_SALARY_LABELS,
    EXPLORADOR_SALARY_ORDER,
    EXPLORADOR_SI_NO,
    EXPLORADOR_VAR_KEYS,
    EXPLORADOR_VARS,
    EXPLORADOR_YEARS,
    build_explorador_data,
    explorador_value,
)
from scripts.site_markdown import (
    md_to_html,
)
from scripts.site_pages import (
    build_codebook,
    build_dashboard,
    build_datasets,
    build_explorador_app,
    build_explorador_page,
    build_explorador_teaser,
    build_global_controls,
    build_landing,
    build_md_page,
    build_podcast,
    build_todo_bar,
    fmt_miles,
    page,
    resource_card,
    topic_card,
)
from scripts.site_text import (
    SHOW_TEXT_TAGS,
    TAG_PREFIX,
    TEXT_DEFAULTS,
    TEXTOS,
    TEXTOS_PATH,
    _texto,
    chart_text,
    load_textos,
    plain,
    set_text_context,
    split_tag,
    txt,
)
from scripts.site_topics import (
    CONFORMITY_COLORS,
    DEFAULT_AREA_GENDER,
    acciones_genero_chart,
    activity_chart,
    age_chart,
    antiguedad_industria_chart,
    aportes_pie_chart,
    area_chart,
    area_evolution_block,
    area_evolution_chart,
    area_gender_block,
    area_gender_data,
    build_calidad_section,
    build_caracterizacion,
    build_comunidad,
    build_condiciones,
    build_formacion,
    build_paridad,
    build_roles,
    build_salarios,
    community_gamejam_chart,
    community_income_chart,
    conciliation_chart,
    conformity_chart,
    contract_conformity_chart,
    contract_distribution_chart,
    currency_chart,
    education_chart,
    equity_by_gender_chart,
    formacion_genero_chart,
    gender_chart,
    gender_gap_chart,
    industry_published_chart,
    instituciones_chart,
    jornada_chart,
    jurisdiction_chart,
    labor_rights_chart,
    leadership_chart,
    modality_by_seniority_chart,
    motives_chart,
    multiempleo_chart,
    origin_chart,
    overtime_by_gender_chart,
    pluriempleo_cond_chart,
    protocol_chart,
    salary_area_chart,
    salary_panel,
    seniority_level_chart,
    sentido_comunidad_chart,
    tipo_aporte_chart,
    tipo_institucion_chart,
    via_aprendizaje_chart,
    violence_by_gender_chart,
    work_form_chart,
)

__all__ = [
    "ACCIONES_LABELS",
    "ACCIONES_ORDER",
    "ACTIVITY_LABELS",
    "ACTIVITY_ORDER",
    "AGE_LABELS",
    "AGE_ORDER",
    "APORTE_LABELS",
    "APORTE_ORDER",
    "AREA_LABELS",
    "AREA_ORDER",
    "CONFORMITY_COLORS",
    "CONTRACT_LABELS",
    "CONTRACT_ORDER",
    "DEFAULT_AREA_GENDER",
    "DEFAULT_YEAR",
    "EDUCATION_LABELS",
    "EDUCATION_ORDER",
    "ESTADO_FORMACION_LABELS",
    "ESTADO_FORMACION_ORDER",
    "EXPLORADOR_DEFAULT",
    "EXPLORADOR_GROUPS",
    "EXPLORADOR_PRESETS",
    "EXPLORADOR_SALARY_LABELS",
    "EXPLORADOR_SALARY_ORDER",
    "EXPLORADOR_SI_NO",
    "EXPLORADOR_VARS",
    "EXPLORADOR_VAR_KEYS",
    "EXPLORADOR_YEARS",
    "GAMEJAM_LABELS",
    "GAMEJAM_ORDER",
    "GENDER_GROUP_COLORS",
    "GENDER_GROUP_LABELS",
    "GENDER_GROUP_ORDER",
    "GENDER_LABELS",
    "GENDER_ORDER",
    "INCOME_LABELS",
    "INCOME_ORDER",
    "INFORMES_URL",
    "LABOR_RIGHTS_LABELS",
    "LABOR_RIGHTS_ORDER",
    "LEADERSHIP_LABELS",
    "LEADERSHIP_ORDER",
    "MODALITY_LABELS",
    "MODALITY_ORDER",
    "MONEDA_LABELS",
    "MONEDA_ORDER",
    "MOTIVE_LABELS",
    "ORIGIN_LABELS",
    "ORIGIN_ORDER",
    "PODCAST_EPISODES",
    "PODCAST_PLAYLIST",
    "PROTOCOL_LABELS",
    "PROTOCOL_ORDER",
    "PUBLISHED_LABELS",
    "PUBLISHED_ORDER",
    "REPO_URL",
    "SENIORITY_LABELS",
    "SENIORITY_ORDER",
    "SENTIDO_LABELS",
    "SENTIDO_ORDER",
    "SHOW_TEXT_TAGS",
    "SITE_URL",
    "TAG_PREFIX",
    "TEXTOS",
    "TEXTOS_PATH",
    "TEXT_DEFAULTS",
    "TIPO_INSTITUCION_LABELS",
    "TIPO_INSTITUCION_ORDER",
    "TOPIC_IDS",
    "VERSION",
    "VIA_APRENDIZAJE_LABELS",
    "YEARS_CALIDAD",
    "YEARS_COMUNIDAD",
    "YEARS_SERIES",
    "YEARS_SERIES_PARIDAD",
    "YEARS_TOPIC",
    "_texto",
    "acciones_genero_chart",
    "activity_chart",
    "age_chart",
    "agg_median",
    "antiguedad_industria_chart",
    "aportes_pie_chart",
    "area_chart",
    "area_evolution_block",
    "area_evolution_chart",
    "area_gender_block",
    "area_gender_data",
    "bar_chart",
    "build_calidad_section",
    "build_caracterizacion",
    "build_codebook",
    "build_comunidad",
    "build_condiciones",
    "build_css",
    "build_dashboard",
    "build_datasets",
    "build_explorador_app",
    "build_explorador_data",
    "build_explorador_js",
    "build_explorador_page",
    "build_explorador_teaser",
    "build_favicon",
    "build_formacion",
    "build_global_controls",
    "build_js",
    "build_landing",
    "build_md_page",
    "build_paridad",
    "build_podcast",
    "build_robots",
    "build_roles",
    "build_salarios",
    "build_sitemap",
    "build_todo_bar",
    "chart_block",
    "chart_tag_text",
    "chart_text",
    "community_gamejam_chart",
    "community_income_chart",
    "conciliation_chart",
    "conformity_chart",
    "contract_conformity_chart",
    "contract_distribution_chart",
    "copy_data",
    "currency_chart",
    "distribution",
    "education_chart",
    "empty_chart",
    "equity_by_gender_chart",
    "esc",
    "explorador_value",
    "fmt_miles",
    "formacion_genero_chart",
    "gender_chart",
    "gender_gap_chart",
    "gender_group",
    "grouped_bar_chart",
    "grouped_h_bar_chart",
    "h_bar_chart",
    "industry_published_chart",
    "instituciones_chart",
    "jornada_chart",
    "jurisdiction_chart",
    "kpi",
    "kpis",
    "labor_rights_chart",
    "leadership_chart",
    "load_textos",
    "main",
    "md_to_html",
    "med",
    "method_note",
    "modality_by_seniority_chart",
    "motives_chart",
    "muestra_2025",
    "multiempleo_chart",
    "origin_chart",
    "overtime_by_gender_chart",
    "page",
    "pct",
    "pie_chart",
    "plain",
    "pluriempleo_cond_chart",
    "protocol_chart",
    "q",
    "read_csv",
    "resource_card",
    "rows_for",
    "salary_area_chart",
    "salary_panel",
    "salary_values",
    "seniority_level_chart",
    "sentido_comunidad_chart",
    "series_bar_chart",
    "set_text_context",
    "share",
    "split_tag",
    "stacked_bar_chart",
    "stacked_h_bar_chart",
    "tipo_aporte_chart",
    "tipo_institucion_chart",
    "topic_card",
    "topic_section",
    "txt",
    "via_aprendizaje_chart",
    "violence_by_gender_chart",
    "violence_share_gender",
    "work_form_chart",
    "year_control",
    "year_panels",
]


def copy_data() -> None:
    out = config.DOCS_DIR / "data"
    out.mkdir(parents=True, exist_ok=True)
    for name in [
        "encuesta_wigar_wide.csv", "encuesta_wigar_multiselect.csv",
        "diccionario.csv", "tipo_cambio.csv", "tipo_cambio_diario.csv", "schema.json",
        "provenance.json", "instituciones_formacion_2025.csv",
    ]:
        src = config.DATA_DIR / name
        if src.exists():
            shutil.copy2(src, out / name)


def main() -> None:
    wide = read_csv(config.DATA_DIR / "encuesta_wigar_wide.csv")
    long_rows = read_csv(config.DATA_DIR / "encuesta_wigar_multiselect.csv")
    dict_rows = read_csv(config.DATA_DIR / "diccionario.csv")
    fx = read_csv(config.DATA_DIR / "tipo_cambio.csv")
    inst_path = config.DATA_DIR / "instituciones_formacion_2025.csv"
    inst_rows = read_csv(inst_path) if inst_path.exists() else []
    set_text_context(wide)

    config.DOCS_DIR.mkdir(exist_ok=True)
    (config.DOCS_DIR / "assets").mkdir(exist_ok=True)
    (config.DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    (config.DOCS_DIR / "assets" / "style.css").write_text(build_css(), encoding="utf-8")
    (config.DOCS_DIR / "assets" / "app.js").write_text(build_js(), encoding="utf-8")
    (config.DOCS_DIR / "assets" / "explorador.js").write_text(build_explorador_js(), encoding="utf-8")
    (config.DOCS_DIR / "assets" / "favicon.svg").write_text(build_favicon(), encoding="utf-8")
    (config.DOCS_DIR / "robots.txt").write_text(build_robots(), encoding="utf-8")
    (config.DOCS_DIR / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8")
    (config.DOCS_DIR / "data").mkdir(parents=True, exist_ok=True)
    explorador_json = json.dumps(build_explorador_data(wide), ensure_ascii=False, separators=(",", ":"))
    (config.DOCS_DIR / "data" / "explorador.json").write_text(explorador_json, encoding="utf-8")
    (config.DOCS_DIR / "assets" / "explorador-data.js").write_text(
        "window.WIGAR_EXPLORADOR = " + explorador_json.replace("</", "<\\/") + ";\n",
        encoding="utf-8",
    )
    (config.DOCS_DIR / "index.html").write_text(build_dashboard(wide, long_rows, inst_rows), encoding="utf-8")
    (config.DOCS_DIR / "explorador.html").write_text(build_explorador_page(), encoding="utf-8")
    (config.DOCS_DIR / "datasets.html").write_text(build_datasets(wide, fx, long_rows), encoding="utf-8")
    (config.DOCS_DIR / "codebook.html").write_text(build_codebook(dict_rows), encoding="utf-8")
    (config.DOCS_DIR / "metodologia.html").write_text(
        build_md_page(config.DOCS_DIR / "metodologia.md", "Metodología", "metodologia.html"), encoding="utf-8"
    )
    (config.DOCS_DIR / "privacidad.html").write_text(
        build_md_page(config.DOCS_DIR / "privacidad.md", "Privacidad", "privacidad.html"), encoding="utf-8"
    )
    (config.DOCS_DIR / "proceso.html").write_text(
        build_md_page(config.DOCS_DIR / "proceso.md", "Proceso", "proceso.html"), encoding="utf-8"
    )
    (config.DOCS_DIR / "decisiones.html").write_text(
        build_md_page(config.DOCS_DIR / "decisiones.md", "Decisiones", ""), encoding="utf-8"
    )
    (config.DOCS_DIR / "modelos.html").write_text(
        build_md_page(config.DOCS_DIR / "modelos.md", "Modelos", ""), encoding="utf-8"
    )
    (config.DOCS_DIR / "glosario.html").write_text(
        build_md_page(config.DOCS_DIR / "glosario.md", "Glosario", ""), encoding="utf-8"
    )
    copy_data()
    print(f"OK: sitio generado en {config.DOCS_DIR}")
    print("    index.html (Tablero), explorador.html, datasets.html, codebook.html, metodologia.html, privacidad.html, proceso.html")


if __name__ == "__main__":
    main()

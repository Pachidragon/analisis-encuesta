# -*- coding: utf-8 -*-
"""Secciones tem?ticas del Tablero y secci?n de calidad del dato."""
from __future__ import annotations

import json
import statistics

from scripts import site_text
from scripts.site_charts import (
    bar_chart,
    chart_block,
    grouped_bar_chart,
    grouped_h_bar_chart,
    h_bar_chart,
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
    LABOR_RIGHTS_LABELS,
    LABOR_RIGHTS_ORDER,
    LEADERSHIP_LABELS,
    LEADERSHIP_ORDER,
    MODALITY_LABELS,
    MONEDA_LABELS,
    MONEDA_ORDER,
    MOTIVE_LABELS,
    ORIGIN_LABELS,
    ORIGIN_ORDER,
    PROTOCOL_LABELS,
    PROTOCOL_ORDER,
    PUBLISHED_LABELS,
    PUBLISHED_ORDER,
    SENIORITY_LABELS,
    SENIORITY_ORDER,
    SENTIDO_LABELS,
    SENTIDO_ORDER,
    TIPO_INSTITUCION_LABELS,
    TIPO_INSTITUCION_ORDER,
    VIA_APRENDIZAJE_LABELS,
    YEARS_CALIDAD,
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
    rows_for,
    salary_values,
    share,
    violence_share_gender,
)
from scripts.site_text import (
    _texto,
    chart_text,
    split_tag,
    txt,
)


def modality_by_seniority_chart(rows: list[dict], year: str) -> str | None:
    groups = [g for g in SENIORITY_ORDER if g != "no_aplica"]
    labels: list[str] = []
    data: list[dict[str, float]] = []
    modalities = ("remoto", "hibrido", "presencial")
    for g in groups:
        sub = [r for r in rows if r["seniority_h"] == g and r["presencialidad_h"] in modalities]
        if len(sub) < 3:
            continue
        labels.append(SENIORITY_LABELS.get(g, g))
        data.append({m: 100 * sum(1 for r in sub if r["presencialidad_h"] == m) / len(sub) for m in modalities})
    if not labels:
        return None
    segments = [
        ("Remoto", [d["remoto"] for d in data], "#b6ff2e"),
        ("Híbrido", [d["hibrido"] for d in data], "#8b5cf6"),
        ("Presencial", [d["presencial"] for d in data], "#ff2d9b"),
    ]
    return stacked_h_bar_chart(chart_text("t058", year=year), labels, segments, value_fmt="{:.0f}%")


def currency_chart(rows: list[dict]) -> tuple[str | None, int]:
    counts: dict[str, int] = {}
    for r in rows:
        value = r.get("moneda") or ""
        if value in MONEDA_ORDER:
            counts[value] = counts.get(value, 0) + 1
    if not counts:
        return None, 0
    total = sum(counts.values())
    items = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    return h_bar_chart(
        chart_text("t258"),
        [MONEDA_LABELS.get(k, k) for k, _ in items],
        [100 * v / total for _, v in items],
        color="#2dd4bf", value_fmt="{:.1f}%", max_value=100,
    ), total


def salary_panel(wide: list[dict], salary_key: str) -> str:
    color = "#b6ff2e"
    years = YEARS_TOPIC
    dist: dict[str, str] = {}
    seniority: dict[str, str | None] = {}
    modality: dict[str, str | None] = {}
    contract: dict[str, str | None] = {}
    for year in years:
        rows = rows_for(wide, year)
        values = salary_values(rows, salary_key)
        dist[year] = bar_chart(
            chart_text("t056", year=year),
            ["P10\nquienes menos cobran", "P50", "P90\nquienes más cobran"],
            [q(values, 0.1), med(values), q(values, 0.9)],
            color=color, value_fmt="{:.2f}",
        )
        sen = [item for item in agg_median(rows, "seniority_h", SENIORITY_ORDER, salary_key)
               if item[0] != "no_aplica"]
        seniority[year] = h_bar_chart(
            chart_text("t057", year=year),
            [SENIORITY_LABELS.get(g, g) for g, _, _ in sen],
            [m for _, _, m in sen],
            color=color, value_fmt="{:.2f}",
        ) if sen else None
        modality[year] = modality_by_seniority_chart(rows, year)
        if year == "2025":
            con = agg_median(rows, "tipo_contrato_h", CONTRACT_ORDER, salary_key)
            contract[year] = h_bar_chart(
                chart_text("t059", year=year),
                [f"{CONTRACT_LABELS.get(g, g)} (n={n})" for g, n, _ in con],
                [m for _, _, m in con],
                color=color, value_fmt="{:.2f}",
            ) if con else None
        else:
            contract[year] = None
    series_values = [med(salary_values(rows_for(wide, y), salary_key)) for y in YEARS_SERIES]
    series = series_bar_chart(
        chart_text("t060"),
        YEARS_SERIES,
        [("Mediana", series_values, color)],
        DEFAULT_YEAR,
        value_fmt="{:.2f}",
        value_inside=True,
        highlight=False,
    )
    cur_chart, cur_n = currency_chart(muestra_2025(wide))
    return (
        chart_block(series, txt("t061"), wide=True)
        + chart_block(year_panels(dist, years), txt("t062"), wide=True)
        + chart_block(year_panels(seniority, years), txt("t063"), wide=True)
        + chart_block(year_panels(modality, years), txt("t064"), wide=True)
        + chart_block(year_panels(contract, years), txt("t065"), wide=True)
        + (chart_block(cur_chart, txt("t259", n=cur_n), wide=True) if cur_chart else "")
    )


def build_salarios(wide: list[dict]) -> str:
    body = (
        f'<div class="topic-head"><a href="#temas" class="back-link">← Volver a temas</a></div>'
        f'<p class="eyebrow">{txt("t050")}</p><h1>{txt("t051")}</h1>'
        f'<p class="lead">{txt("t052")}</p>'
        + salary_panel(wide, "salary_usd_hour_clean_oficial")
        + f'<p class="muted">{txt("t066")}</p>'
    )
    return topic_section("salarios", "Salarios", body)


def gender_gap_chart(rows: list[dict], salary_key: str = "salary_usd_hour_clean_oficial") -> str | None:
    labels, women, men = [], [], []
    for seniority in ["junior", "semi_senior", "senior", "lead", "direccion"]:
        w = salary_values(rows, salary_key, gender="mujer_cis", seniority=seniority)
        m = salary_values(rows, salary_key, gender="varon_cis", seniority=seniority)
        if len(w) >= 5 and len(m) >= 5:
            labels.append(SENIORITY_LABELS[seniority])
            women.append(statistics.median(w))
            men.append(statistics.median(m))
    if not labels:
        return None
    return grouped_bar_chart(
        chart_text("t077", year=rows[0]['ola']),
        labels,
        [("Mujeres", women, "#ff2d9b"), ("Varones", men, "#b6ff2e")],
        value_fmt="{:.2f}",
    )


def violence_by_gender_chart(rows: list[dict]) -> str:
    labels, values = [], []
    for g, label in [("mujer_cis", "Mujeres"), ("varon_cis", "Varones"), ("no_binario", "No binario")]:
        v = violence_share_gender(rows, g)
        sub = [r for r in rows if r["genero_h"] == g and r["violencia"] in ("true", "false")]
        if v is not None:
            labels.append(f"{label} (n={len(sub)})")
            values.append(v)
    return bar_chart(chart_text("t078", year=rows[0]['ola']), labels, values, color="#ff2d9b",
                     value_fmt="{:.1f}%", max_value=100)


def equity_by_gender_chart(rows: list[dict]) -> str:
    labels, values = [], []
    for g, label in [("mujer_cis", "Mujeres"), ("varon_cis", "Varones"), ("no_binario", "No binario")]:
        sub = [r for r in rows if r["genero_h"] == g and r["equidad_salarial_h"] in ("si", "no", "no_sabe")]
        if sub:
            labels.append(f"{label} (n={len(sub)})")
            values.append(100 * sum(1 for r in sub if r["equidad_salarial_h"] == "no") / len(sub))
    return bar_chart(chart_text("t079", year=rows[0]['ola']), labels, values, color="#8b5cf6",
                     value_fmt="{:.1f}%", max_value=100)


def leadership_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "liderazgo_genero_h", LEADERSHIP_ORDER)
    if not dist:
        return None
    return bar_chart(
        chart_text("t080", year=rows[0]['ola']),
        [LEADERSHIP_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#b6ff2e", value_fmt="{:.1f}%", max_value=100,
    )


def overtime_by_gender_chart(rows: list[dict]) -> str | None:
    groups = [g for g in GENDER_GROUP_ORDER if any(gender_group(r) == g for r in rows)]
    if not groups or not any(r.get("horas_extras_h") in ("si", "no") for r in rows):
        return None
    labels, si_vals, no_vals = [], [], []
    for g in groups:
        sub = [r for r in rows if gender_group(r) == g and r.get("horas_extras_h") in ("si", "no")]
        if not sub:
            continue
        labels.append(GENDER_GROUP_LABELS[g])
        si_vals.append(100 * sum(1 for r in sub if r["horas_extras_h"] == "si") / len(sub))
        no_vals.append(100 * sum(1 for r in sub if r["horas_extras_h"] == "no") / len(sub))
    return grouped_bar_chart(
        chart_text("t247"),
        labels,
        [("Sí", si_vals, "#ff2d9b"), ("No", no_vals, "#b6ff2e")],
        value_fmt="{:.1f}%", max_value=100,
    )


def acciones_genero_chart(rows: list[dict], long_rows: list[dict]) -> str | None:
    sample_groups: dict[str, set[str]] = {g: set() for g in GENDER_GROUP_ORDER}
    for r in rows:
        sample_groups[gender_group(r)].add(r["resp_id"])
    counts: dict[str, dict[str, int]] = {g: {} for g in GENDER_GROUP_ORDER}
    for lr in long_rows:
        if lr["ola"] != "2025" or lr["variable"] != "accion_genero":
            continue
        for g, ids in sample_groups.items():
            if lr["resp_id"] in ids:
                counts[g][lr["opcion"]] = counts[g].get(lr["opcion"], 0) + 1
                break
    labels = [ACCIONES_LABELS[code] for code in ACCIONES_ORDER]
    series = []
    for g in GENDER_GROUP_ORDER:
        total = len(sample_groups[g])
        if not total:
            continue
        values = [100 * counts[g].get(code, 0) / total for code in ACCIONES_ORDER]
        series.append((f"{GENDER_GROUP_LABELS[g]} (n={total})", values, GENDER_GROUP_COLORS[g]))
    if not series:
        return None
    return grouped_h_bar_chart(
        chart_text("t248"), labels, series,
        value_fmt="{:.1f}%", max_value=100, left=300,
    )


def build_paridad(wide: list[dict], long_rows: list[dict]) -> str:
    gap: dict[str, str | None] = {}
    violence: dict[str, str] = {}
    equity: dict[str, str] = {}
    leadership: dict[str, str | None] = {}
    for year in YEARS_SERIES_PARIDAD:
        rows = rows_for(wide, year)
        gap[year] = gender_gap_chart(rows)
        violence[year] = violence_by_gender_chart(rows)
        equity[year] = equity_by_gender_chart(rows)
        leadership[year] = leadership_chart(rows)
    protocol = {y: protocol_chart(rows_for(wide, y)) for y in YEARS_TOPIC}
    sample_rows = muestra_2025(wide)
    overtime = overtime_by_gender_chart(sample_rows)
    acciones = acciones_genero_chart(sample_rows, long_rows)
    violence_series = series_bar_chart(
        chart_text("t081"),
        YEARS_SERIES_PARIDAD,
        [
            ("Mujeres", [violence_share_gender(rows_for(wide, y), "mujer_cis") for y in YEARS_SERIES_PARIDAD], "#ff2d9b"),
            ("Varones", [violence_share_gender(rows_for(wide, y), "varon_cis") for y in YEARS_SERIES_PARIDAD], "#b6ff2e"),
        ],
        DEFAULT_YEAR,
        value_fmt="{:.1f}%",
        max_value=100,
    )
    body = (
        f'<div class="topic-head"><a href="#temas" class="back-link">← Volver a temas</a></div>'
        f'<p class="eyebrow">{txt("t070")}</p><h1>{txt("t071")}</h1>'
        f'<p class="lead">{txt("t072")}</p>'
        + chart_block(year_panels(gap, YEARS_TOPIC), txt("t082"), wide=True)
        + method_note()
        + chart_block(year_panels(violence, YEARS_TOPIC), txt("t083"), wide=True)
        + chart_block(year_panels(equity, YEARS_TOPIC), txt("t084"), wide=True)
        + chart_block(year_panels(leadership, YEARS_TOPIC), txt("t085"), wide=True)
        + chart_block(violence_series, txt("t086"), wide=True)
        + (chart_block(overtime, txt("t249"), wide=True) if overtime else "")
        + (chart_block(acciones, txt("t250"), wide=True) if acciones else "")
        + chart_block(year_panels(protocol, YEARS_TOPIC), txt("t102"), wide=True)
        + f'<p class="muted">{txt("t087")}</p>'
    )
    return topic_section("paridad", "Paridad de género", body)


CONFORMITY_COLORS = ["#ff2d9b", "#ff8ad1", "#c4b5fd", "#a3e635", "#b6ff2e"]


def conformity_chart(rows: list[dict]) -> str:
    vals = [int(r["conformidad_sueldo_1_5"]) for r in rows if r["conformidad_sueldo_1_5"]]
    if not vals:
        return ""
    total = len(vals)
    values = [100 * sum(1 for v in vals if v == k) / total for k in range(1, 6)]
    segments = [(str(k), [values[k - 1]], color) for k, color in zip(range(1, 6), CONFORMITY_COLORS)]
    return stacked_h_bar_chart(
        chart_text("t095", year=rows[0]['ola']),
        [rows[0]['ola']],
        segments,
        value_fmt="{:.1f}%",
    )


def motives_chart(rows: list[dict], long_rows: list[dict]) -> str | None:
    year = rows[0]["ola"]
    counts: dict[str, int] = {}
    for r in long_rows:
        if r["ola"] == year and r["variable"] == "violencia_motivo":
            counts[r["opcion"]] = counts.get(r["opcion"], 0) + 1
    if not counts:
        return None
    top = sorted(counts.items(), key=lambda x: -x[1])[:8]
    return h_bar_chart(
        chart_text("t096", year=year),
        [MOTIVE_LABELS.get(k, k) for k, _ in top],
        [v for _, v in top],
        color="#ff2d9b", value_fmt="{:.0f}",
    )


def protocol_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "protocolo_genero_h", PROTOCOL_ORDER)
    if not dist:
        return None
    return bar_chart(
        chart_text("t097", year=rows[0]['ola']),
        [PROTOCOL_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#8b5cf6", value_fmt="{:.1f}%", max_value=100,
    )


def conciliation_chart(rows: list[dict]) -> str | None:
    sub = [r for r in rows if r["conciliacion_dificil"]]
    if not sub:
        return None
    total = len(sub)
    return bar_chart(
        chart_text("t098", year=rows[0]['ola']),
        ["Difícil", "No difícil"],
        [100 * sum(1 for r in sub if r["conciliacion_dificil"] == "dificil") / total,
         100 * sum(1 for r in sub if r["conciliacion_dificil"] == "no_dificil") / total],
        color="#ff2d9b", value_fmt="{:.1f}%", max_value=100,
    )


def pluriempleo_cond_chart(rows: list[dict]) -> str | None:
    sub = [r for r in rows if r.get("multiempleo") in ("true", "false")]
    if not sub:
        return None
    total = len(sub)
    return bar_chart(
        chart_text("t228"),
        ["Un trabajo", "Más de un trabajo"],
        [100 * sum(1 for r in sub if r["multiempleo"] == "false") / total,
         100 * sum(1 for r in sub if r["multiempleo"] == "true") / total],
        color="#ff2d9b", value_fmt="{:.1f}%", max_value=100,
    )


def activity_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "actividad_empresa_h", ACTIVITY_ORDER)
    if not dist:
        return None
    return h_bar_chart(
        chart_text("t229"),
        [ACTIVITY_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#8b5cf6", value_fmt="{:.1f}%", max_value=100, left=300,
    )


def origin_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "origen_empresa_h", ORIGIN_ORDER)
    if not dist:
        return None
    return bar_chart(
        chart_text("t230"),
        [ORIGIN_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#2dd4bf", value_fmt="{:.1f}%", max_value=100,
    )


def contract_distribution_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "tipo_contrato_h", CONTRACT_ORDER)
    if not dist:
        return None
    return bar_chart(
        chart_text("t231"),
        [CONTRACT_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#b6ff2e", value_fmt="{:.1f}%", max_value=100,
    )


def contract_conformity_chart(rows: list[dict]) -> str | None:
    vals = [int(r["conformidad_contratacion_1_5"]) for r in rows if r.get("conformidad_contratacion_1_5")]
    if not vals:
        return None
    total = len(vals)
    values = [100 * sum(1 for v in vals if v == k) / total for k in range(1, 6)]
    return bar_chart(
        chart_text("t232"),
        ["1", "2", "3", "4", "5"],
        values,
        color="#8b5cf6", value_fmt="{:.1f}%", max_value=100,
    )


def tipo_aporte_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "tipo_aporte_h", APORTE_ORDER)
    if not dist:
        return None
    return h_bar_chart(
        chart_text("t233"),
        [APORTE_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#ff2d9b", value_fmt="{:.1f}%", max_value=100, left=270,
    )


def aportes_pie_chart(rows: list[dict]) -> str | None:
    sub = [r for r in rows if r.get("aportes_jubilatorios_h") in ("si", "no")]
    if not sub:
        return None
    si = sum(1 for r in sub if r["aportes_jubilatorios_h"] == "si")
    no = sum(1 for r in sub if r["aportes_jubilatorios_h"] == "no")
    return pie_chart(
        chart_text("t234"),
        ["Sí", "No"],
        [si, no],
        ["#b6ff2e", "#ff2d9b"],
    )


def jornada_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "jornada_h", ["full_time", "part_time"])
    if not dist:
        return None
    labels = {"full_time": "Full time", "part_time": "Part time"}
    return bar_chart(
        chart_text("t235"),
        [labels.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#8b5cf6", value_fmt="{:.1f}%", max_value=100,
    )


def labor_rights_chart(sample_ids: set[str], long_rows: list[dict]) -> str | None:
    if not sample_ids:
        return None
    counts: dict[str, int] = {}
    for lr in long_rows:
        if lr["ola"] == "2025" and lr["variable"] == "beneficio" and lr["resp_id"] in sample_ids:
            code = lr["opcion"]
            if code in LABOR_RIGHTS_LABELS:
                counts[code] = counts.get(code, 0) + 1
    if not counts:
        return None
    total = len(sample_ids)
    return h_bar_chart(
        chart_text("t236"),
        [LABOR_RIGHTS_LABELS[code] for code in LABOR_RIGHTS_ORDER],
        [100 * counts.get(code, 0) / total for code in LABOR_RIGHTS_ORDER],
        color="#ff2d9b", value_fmt="{:.1f}%", max_value=100, left=330,
    )


def build_condiciones(wide: list[dict], long_rows: list[dict]) -> str:
    conformity = {y: conformity_chart(rows_for(wide, y)) for y in YEARS_TOPIC}
    motives = {y: motives_chart(rows_for(wide, y), long_rows) for y in YEARS_TOPIC}
    protocol = {y: protocol_chart(rows_for(wide, y)) for y in YEARS_TOPIC}
    conciliation = {y: conciliation_chart(rows_for(wide, y)) if y == "2025" else None for y in YEARS_TOPIC}
    means = []
    for y in YEARS_SERIES:
        vals = [int(r["conformidad_sueldo_1_5"]) for r in rows_for(wide, y) if r["conformidad_sueldo_1_5"]]
        means.append(statistics.mean(vals) if vals else None)
    series = series_bar_chart(chart_text("t099"), YEARS_SERIES,
                              [("Media 1-5", means, "#b6ff2e")], DEFAULT_YEAR,
                              value_fmt="{:.2f}", max_value=5)
    sample_rows = muestra_2025(wide)
    sample_ids = {r["resp_id"] for r in sample_rows}
    new_cards = [
        (pluriempleo_cond_chart(sample_rows), txt("t238")),
        ("sub2", ""),
        (activity_chart(sample_rows), txt("t239")),
        (origin_chart(sample_rows), txt("t240")),
        (contract_distribution_chart(sample_rows), txt("t241")),
        (contract_conformity_chart(sample_rows), txt("t242")),
        (tipo_aporte_chart(sample_rows), txt("t243")),
        (aportes_pie_chart(sample_rows), txt("t244")),
        (jornada_chart(sample_rows), txt("t245")),
    ]
    parts = []
    for chart, caption in new_cards:
        if chart == "sub2":
            parts.append(f'<h2>{txt("t246")}</h2>')
            continue
        if chart:
            parts.append(chart_block(chart, caption, wide=True))
    parts.append(chart_block(year_panels(protocol, YEARS_TOPIC), txt("t102"), wide=True))
    rights = labor_rights_chart(sample_ids, long_rows)
    if rights:
        parts.append(chart_block(rights, txt("t237"), wide=True))
    parts.append(chart_block(year_panels(conformity, YEARS_TOPIC), txt("t100"), wide=True))
    parts.append(chart_block(year_panels(motives, YEARS_TOPIC), txt("t101"), wide=True))
    parts.append(chart_block(year_panels(conciliation, YEARS_TOPIC), txt("t103"), wide=True))
    parts.append(chart_block(series, txt("t104"), wide=True))
    body = (
        f'<div class="topic-head"><a href="#temas" class="back-link">← Volver a temas</a></div>'
        f'<p class="eyebrow">{txt("t090")}</p><h1>{txt("t091")}</h1>'
        f'<p class="lead">{txt("t092")}</p>'
        + "".join(parts)
        + f'<p class="muted">{txt("t105")}</p>'
    )
    return topic_section("condiciones", "Condiciones de trabajo", body)


def area_chart(rows: list[dict]) -> str | None:
    counts: dict[str, int] = {}
    for r in rows:
        if r["area_principal_h"]:
            counts[r["area_principal_h"]] = counts.get(r["area_principal_h"], 0) + 1
    if not counts:
        return None
    total = sum(counts.values())
    top = sorted(counts.items(), key=lambda x: -x[1])[:8]
    return h_bar_chart(
        chart_text("t113", year=rows[0]['ola'], total=total),
        [f"{AREA_LABELS.get(a, a)} ({100*v/total:.1f}%)" for a, v in top],
        [v for _, v in top],
        color="#b6ff2e", value_fmt="{:.0f}",
    )


def salary_area_chart(rows: list[dict], salary_key: str = "salary_usd_hour_clean_oficial") -> str | None:
    items = agg_median(rows, "area_principal_h", AREA_ORDER, salary_key)
    if not items:
        return None
    return h_bar_chart(
        chart_text("t114", year=rows[0]['ola']),
        [f"{AREA_LABELS.get(g, g)} (n={n})" for g, n, _ in items],
        [m for _, _, m in items],
        color="#b6ff2e", value_fmt="{:.2f}",
    )


def area_evolution_chart(wide: list[dict], area: str) -> str | None:
    values: list[float | None] = []
    for year in YEARS_TOPIC:
        vals = salary_values([r for r in rows_for(wide, year) if r["area_principal_h"] == area])
        values.append(statistics.median(vals) if len(vals) >= 5 else None)
    if all(v is None for v in values):
        return None
    return series_bar_chart(
        chart_text("t122", area=AREA_LABELS.get(area, area)),
        YEARS_TOPIC,
        [("Mediana", values, "#b6ff2e")],
        DEFAULT_YEAR,
        value_fmt="{:.2f}",
        value_inside=True,
    )


def area_evolution_block(wide: list[dict]) -> str:
    options, panels = [], []
    first = True
    for area in AREA_ORDER:
        chart = area_evolution_chart(wide, area)
        if not chart:
            continue
        selected = " selected" if first else ""
        options.append(
            f'<option value="{esc(area)}"{selected}>{esc(AREA_LABELS.get(area, area))}</option>'
        )
        active = " is-active" if first else ""
        panels.append(
            f'<div class="area-panel{active}" data-area-panel="{esc(area)}">{chart}</div>'
        )
        first = False
    if not panels:
        return ""
    selector = (
        f'<label class="area-select"><span>{txt("t123")}</span>'
        f'<select data-area-select>{"".join(options)}</select></label>'
    )
    content = f'<div class="area-evolution">{selector}<div class="area-panels">{"".join(panels)}</div></div>'
    return chart_block(content, txt("t121"), wide=True)


def multiempleo_chart(rows: list[dict]) -> str | None:
    sub = [r for r in rows if r["multiempleo"] in ("true", "false")]
    if not sub:
        return None
    total = len(sub)
    return bar_chart(
        chart_text("t115", year=rows[0]['ola']),
        ["Un trabajo", "Más de un trabajo"],
        [100 * sum(1 for r in sub if r["multiempleo"] == "false") / total,
         100 * sum(1 for r in sub if r["multiempleo"] == "true") / total],
        color="#ff2d9b", value_fmt="{:.1f}%", max_value=100,
    )


DEFAULT_AREA_GENDER = ["arte", "desarrollo", "management"]


def area_gender_data(wide: list[dict]) -> list[dict]:
    rows = muestra_2025(wide)
    areas = []
    for area in AREA_ORDER:
        sub = [r for r in rows if r.get("area_principal_h") == area]
        if not sub:
            continue
        counts = {
            g: sum(1 for r in sub if gender_group(r) == g)
            for g in GENDER_GROUP_ORDER
        }
        areas.append({
            "code": area,
            "label": AREA_LABELS.get(area, area),
            "counts": counts,
            "n": len(sub),
        })
    return areas


def area_gender_block(wide: list[dict]) -> str:
    areas = area_gender_data(wide)
    if not areas:
        return ""
    by_code = {a["code"]: a for a in areas}
    default = [c for c in DEFAULT_AREA_GENDER if c in by_code] or [a["code"] for a in areas[:3]]
    segments: list[tuple[str, list[float], str]] = []
    for g in GENDER_GROUP_ORDER:
        values = []
        for code in default:
            area = by_code[code]
            total = sum(area["counts"].values()) or 1
            values.append(100 * area["counts"].get(g, 0) / total)
        segments.append((GENDER_GROUP_LABELS[g], values, GENDER_GROUP_COLORS[g]))
    initial = stacked_bar_chart(
        chart_text("t251"),
        [by_code[c]["label"] for c in default],
        segments,
    )
    options = []
    for area in areas:
        code = area["code"]
        checked = " checked" if code in default else ""
        disabled = " disabled" if len(default) >= 3 and code not in default else ""
        options.append(
            f'<label class="area-gender-option">'
            f'<input type="checkbox" data-area-gender-option value="{esc(code)}"{checked}{disabled}>'
            f'<span>{esc(area["label"])} (n={area["n"]})</span></label>'
        )
    tag_id, title_plain = split_tag(_texto("t251"))
    cfg = {
        "title": title_plain,
        "tag": tag_id if site_text.SHOW_TEXT_TAGS else "",
        "series": GENDER_GROUP_ORDER,
        "labels": GENDER_GROUP_LABELS,
        "colors": [GENDER_GROUP_COLORS[g] for g in GENDER_GROUP_ORDER],
        "areas": areas,
        "default": default,
    }
    cfg_json = json.dumps(cfg, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    controls = (
        f'<div class="area-gender-controls">'
        f'<span class="area-gender-label">{txt("t253")}</span>'
        + "".join(options) + '</div>'
    )
    content = (
        f'<div class="area-gender-block" data-area-gender-root>'
        f'{controls}<div data-area-gender-chart>{initial}</div></div>'
        f'<script type="application/json" id="roles-area-gender-data">{cfg_json}</script>'
    )
    return chart_block(content, txt("t252"), wide=True)


def build_roles(wide: list[dict]) -> str:
    areas = {y: area_chart(rows_for(wide, y)) for y in YEARS_TOPIC}
    salaries_of = {y: salary_area_chart(rows_for(wide, y), "salary_usd_hour_clean_oficial") for y in YEARS_TOPIC}
    multi = {y: multiempleo_chart(rows_for(wide, y)) if y == "2025" else None for y in YEARS_TOPIC}
    top_areas = ["desarrollo", "arte", "management", "game_design"]
    area_series = series_bar_chart(
        chart_text("t116"),
        YEARS_TOPIC,
        [
            (
                AREA_LABELS[a],
                [
                    100 * sum(1 for r in rows_for(wide, y) if r["area_principal_h"] == a)
                    / max(sum(1 for r in rows_for(wide, y) if r["area_principal_h"]), 1)
                    for y in YEARS_TOPIC
                ],
                color,
            )
            for a, color in zip(top_areas, ["#b6ff2e", "#2dd4bf", "#8b5cf6", "#ff2d9b"])
        ],
        DEFAULT_YEAR,
        value_fmt="{:.1f}%",
    )
    body = (
        f'<div class="topic-head"><a href="#temas" class="back-link">← Volver a temas</a></div>'
        f'<p class="eyebrow">{txt("t110")}</p><h1>{txt("t111")}</h1>'
        f'<p class="lead">{txt("t112")}</p>'
        + chart_block(year_panels(areas, YEARS_TOPIC), txt("t117"), wide=True)
        + chart_block(year_panels(salaries_of, YEARS_TOPIC), txt("t118"), wide=True)
        + area_gender_block(wide)
        + method_note()
        + chart_block(year_panels(multi, YEARS_TOPIC), txt("t119"), wide=True)
        + chart_block(area_series, txt("t120"), wide=True)
        + area_evolution_block(wide)
    )
    return topic_section("roles", "Roles", body)


def community_gamejam_chart(rows: list[dict]) -> tuple[str | None, int]:
    base = [r for r in rows if r["comunidad"] == "true" and r["game_jam_h"] in GAMEJAM_ORDER]
    if not base:
        return None, 0
    participated = 100 * sum(1 for r in base if r["game_jam_h"] != "no") / len(base)
    return bar_chart(
        chart_text("t146"),
        ["Participó", "No participó"],
        [participated, 100 - participated],
        color="#b6ff2e", value_fmt="{:.1f}%", max_value=100,
    ), len(base)


def industry_published_chart(rows: list[dict]) -> tuple[str | None, int]:
    base = [r for r in rows if r["trabaja_industria"] == "true"
            and r["juegos_publicados_h"] in PUBLISHED_ORDER]
    if not base:
        return None, 0
    participated = 100 * sum(1 for r in base if r["juegos_publicados_h"] != "no") / len(base)
    return bar_chart(
        chart_text("t147"),
        ["Participó", "No participó"],
        [participated, 100 - participated],
        color="#8b5cf6", value_fmt="{:.1f}%", max_value=100,
    ), len(base)


def community_income_chart(rows: list[dict]) -> str | None:
    series = []
    for value, name, color in [
        ("true", "En comunidad", "#b6ff2e"),
        ("false", "No en comunidad", "#ff2d9b"),
    ]:
        sub = [r for r in rows if r["comunidad"] == value
               and r["ingresos_publicacion_h"] in INCOME_ORDER]
        if not sub:
            continue
        total = len(sub)
        series.append((
            f"{name} (n={total})",
            [100 * sum(1 for r in sub if r["ingresos_publicacion_h"] == opt) / total
             for opt in INCOME_ORDER],
            color,
        ))
    if len(series) < 2:
        return None
    return grouped_bar_chart(
        chart_text("t148"),
        [INCOME_LABELS[o] for o in INCOME_ORDER],
        series,
        value_fmt="{:.1f}%",
        max_value=100,
    )


def sentido_comunidad_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "sentido_comunidad_h", SENTIDO_ORDER)
    if not dist:
        return None
    return h_bar_chart(
        chart_text("t260"),
        [SENTIDO_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#8b5cf6", value_fmt="{:.1f}%", max_value=100, left=270,
    )


def build_comunidad(wide: list[dict]) -> str:
    rows = rows_for(wide, "2025")
    sentido_chart = sentido_comunidad_chart(muestra_2025(wide))
    community = share(rows, "comunidad", "true", ("true", "false"))
    gamejam_any = 100 - (share(rows, "game_jam_h", "no", GAMEJAM_ORDER) or 0)
    published_any = 100 - (share(rows, "juegos_publicados_h", "no", PUBLISHED_ORDER) or 0)
    income_any = (share(rows, "ingresos_publicacion_h", "esporadicos", INCOME_ORDER) or 0) + (share(rows, "ingresos_publicacion_h", "regulares", INCOME_ORDER) or 0)
    gamejam_dist = distribution(rows, "game_jam_h", GAMEJAM_ORDER)
    gamejam_chart = bar_chart(chart_text("t138"), [GAMEJAM_LABELS.get(g, g) for g, _, _ in gamejam_dist],
                              [v for _, _, v in gamejam_dist], color="#b6ff2e", value_fmt="{:.1f}%", max_value=100)
    published_dist = distribution(rows, "juegos_publicados_h", PUBLISHED_ORDER)
    published_chart = bar_chart(chart_text("t139"), [PUBLISHED_LABELS.get(g, g) for g, _, _ in published_dist],
                                [v for _, _, v in published_dist], color="#8b5cf6", value_fmt="{:.1f}%", max_value=100)
    income_dist = distribution(rows, "ingresos_publicacion_h", INCOME_ORDER)
    income_chart = bar_chart(chart_text("t140"), [INCOME_LABELS.get(g, g) for g, _, _ in income_dist],
                             [v for _, _, v in income_dist], color="#ff2d9b", value_fmt="{:.1f}%", max_value=100)
    cross_gamejam, n_cross_gamejam = community_gamejam_chart(rows)
    cross_published, n_cross_published = industry_published_chart(rows)
    cross_income = community_income_chart(rows)
    body = (
        f'<div class="topic-head"><a href="#temas" class="back-link">← Volver a temas</a></div>'
        f'<p class="eyebrow">{txt("t130")}</p><h1>{txt("t131")}</h1>'
        f'<p class="lead">{txt("t132")}</p>'
        + kpis([
            (f"{community:.1f}%" if community is not None else "—", txt("t133")),
            (f"{gamejam_any:.1f}%", txt("t134")),
            (f"{published_any:.1f}%", txt("t135")),
            (f"{income_any:.1f}%", txt("t136")),
        ])
        + '<div class="charts">'
        + (chart_block(sentido_chart, txt("t261"), wide=True) if sentido_chart else "")
        + chart_block(gamejam_chart, txt("t142"), wide=True)
        + chart_block(published_chart, txt("t143"), wide=True)
        + chart_block(income_chart, txt("t144"), wide=True)
        + (chart_block(cross_gamejam, f'{txt("t149")} (n={n_cross_gamejam})', wide=True)
           if cross_gamejam else "")
        + (chart_block(cross_published, f'{txt("t150")} (n={n_cross_published})', wide=True)
           if cross_published else "")
        + (chart_block(cross_income, txt("t151"), wide=True) if cross_income else "")
        + '</div>'
        + f'<p class="muted">{txt("t145")}</p>'
    )
    return topic_section("comunidad", "Comunidad y publicación", body)


def gender_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "genero_h", GENDER_ORDER)
    if not dist:
        return None
    return h_bar_chart(
        chart_text("t203"),
        [f"{GENDER_LABELS.get(g, g)} (n={n})" for g, n, _ in dist],
        [v for _, _, v in dist],
        color="#ff2d9b", value_fmt="{:.1f}%", max_value=100,
    )


def age_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "grupo_etario", AGE_ORDER)
    if not dist:
        return None
    return bar_chart(
        chart_text("t204"),
        [AGE_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#8b5cf6", value_fmt="{:.1f}%", max_value=100,
    )


def jurisdiction_chart(rows: list[dict]) -> str | None:
    counts: dict[str, int] = {}
    for r in rows:
        p = r.get("provincia_h") or ""
        if p:
            counts[p] = counts.get(p, 0) + 1
    if not counts:
        return None
    total = sum(counts.values())
    items = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    return h_bar_chart(
        chart_text("t205"),
        [f"{p} (n={n})" for p, n in items],
        [100 * n / total for _, n in items],
        color="#2dd4bf", value_fmt="{:.1f}%", max_value=100,
    )


def education_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "nivel_educativo_h", EDUCATION_ORDER)
    if not dist:
        return None
    return bar_chart(
        chart_text("t206"),
        [EDUCATION_LABELS.get(g, g).replace(" / ", " /\n") for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#b6ff2e", value_fmt="{:.1f}%", max_value=100,
    )


def work_form_chart(rows: list[dict]) -> str | None:
    order = ["remoto", "hibrido", "presencial"]
    dist = distribution(rows, "presencialidad_h", order)
    if not dist:
        return None
    return bar_chart(
        chart_text("t207"),
        [MODALITY_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#ff8ad1", value_fmt="{:.1f}%", max_value=100,
    )


def antiguedad_industria_chart(rows: list[dict]) -> str | None:
    buckets = [
        ("Menos de 1", lambda v: v < 1),
        ("1-2", lambda v: 1 <= v < 3),
        ("3-5", lambda v: 3 <= v < 6),
        ("6-10", lambda v: 6 <= v <= 10),
        ("11-15", lambda v: 11 <= v <= 15),
        ("16+", lambda v: v >= 16),
    ]
    vals = [float(r["antiguedad_industria"]) for r in rows if r.get("antiguedad_industria")]
    if not vals:
        return None
    total = len(vals)
    counts = [sum(1 for v in vals if fn(v)) for _, fn in buckets]
    return bar_chart(
        chart_text("t254"),
        [label for label, _ in buckets],
        [100 * c / total for c in counts],
        color="#2dd4bf", value_fmt="{:.1f}%", max_value=100,
    )


def seniority_level_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "seniority_h", SENIORITY_ORDER)
    if not dist:
        return None
    return bar_chart(
        chart_text("t255"),
        [SENIORITY_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#b6ff2e", value_fmt="{:.1f}%", max_value=100,
    )


def build_caracterizacion(wide: list[dict]) -> str:
    rows = muestra_2025(wide)
    ages = [int(r["edad"]) for r in rows if r["edad"]]
    median_age = statistics.median(ages) if ages else None
    mediana = f"{median_age:.0f}" if median_age is not None else "—"
    cards = [
        (gender_chart(rows), txt("t208")),
        (age_chart(rows), txt("t209", mediana=mediana)),
        (jurisdiction_chart(rows), txt("t210")),
        (education_chart(rows), txt("t211")),
        (work_form_chart(rows), txt("t212")),
        (antiguedad_industria_chart(rows), txt("t256")),
        (seniority_level_chart(rows), txt("t257")),
    ]
    charts = "".join(
        chart_block(chart, caption, wide=True)
        for chart, caption in cards
        if chart
    )
    body = (
        f'<div class="topic-head"><a href="#temas" class="back-link">← Volver a temas</a></div>'
        f'<p class="eyebrow">{txt("t200")}</p><h1>{txt("t201")}</h1>'
        f'<p class="lead">{txt("t202")}</p>'
        f'<div class="charts">{charts}</div>'
        f'<p class="muted">{txt("t213")}</p>'
    )
    return topic_section("caracterizacion", "Caracterización Socio-Demográfica", body)


def via_aprendizaje_chart(sample_ids: set[str], long_rows: list[dict]) -> str | None:
    counts: dict[str, int] = {}
    for r in long_rows:
        if (
            r["ola"] == "2025"
            and r["variable"] == "via_aprendizaje"
            and r["resp_id"] in sample_ids
        ):
            counts[r["opcion"]] = counts.get(r["opcion"], 0) + 1
    if not counts or not sample_ids:
        return None
    total = len(sample_ids)
    items = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    return h_bar_chart(
        chart_text("t219"),
        [VIA_APRENDIZAJE_LABELS.get(k, k) for k, _ in items],
        [100 * v / total for _, v in items],
        color="#8b5cf6", value_fmt="{:.1f}%", max_value=100,
    )


def formacion_genero_chart(rows: list[dict]) -> str | None:
    genders = [
        g for g in GENDER_ORDER
        if any(r.get("genero_h") == g for r in rows)
    ]
    if not genders:
        return None
    colors = ["#b6ff2e", "#8b5cf6", "#ff2d9b", "#a78bfa"]
    segments: list[tuple[str, list[float], str]] = []
    for state, color in zip(ESTADO_FORMACION_ORDER, colors):
        values: list[float] = []
        for g in genders:
            sub = [
                r for r in rows
                if r.get("genero_h") == g
                and r.get("estado_formacion_vj_h") in ESTADO_FORMACION_ORDER
            ]
            values.append(
                100 * sum(1 for r in sub if r["estado_formacion_vj_h"] == state) / len(sub)
                if sub else 0
            )
        segments.append((ESTADO_FORMACION_LABELS[state], values, color))
    return stacked_bar_chart(
        chart_text("t220"),
        [GENDER_LABELS.get(g, g) for g in genders],
        segments,
    )


def tipo_institucion_chart(rows: list[dict]) -> str | None:
    dist = distribution(rows, "tipo_institucion_formacion_h", TIPO_INSTITUCION_ORDER)
    if not dist:
        return None
    return bar_chart(
        chart_text("t221"),
        [TIPO_INSTITUCION_LABELS.get(g, g) for g, _, _ in dist],
        [v for _, _, v in dist],
        color="#b6ff2e", value_fmt="{:.1f}%", max_value=100,
    )


def instituciones_chart(inst_rows: list[dict], sample_total: int) -> str | None:
    items = []
    for r in inst_rows:
        try:
            n = int(r["n"])
        except (KeyError, ValueError):
            continue
        if n >= 5:
            items.append((r["institucion"], n))
    if not items or not sample_total:
        return None
    items.sort(key=lambda x: (-x[1], x[0]))
    return h_bar_chart(
        chart_text("t222"),
        [name for name, _ in items],
        [100 * n / sample_total for _, n in items],
        color="#ff2d9b", value_fmt="{:.1f}%", max_value=100, left=290,
    )


def build_formacion(wide: list[dict], long_rows: list[dict], inst_rows: list[dict]) -> str:
    rows = muestra_2025(wide)
    sample_ids = {r["resp_id"] for r in rows}
    n_tipo = sum(
        1 for r in rows
        if r.get("tipo_institucion_formacion_h") in TIPO_INSTITUCION_ORDER
    )
    cards = [
        (via_aprendizaje_chart(sample_ids, long_rows), txt("t223")),
        (formacion_genero_chart(rows), txt("t224")),
        (tipo_institucion_chart(rows), txt("t225", n=n_tipo)),
        (instituciones_chart(inst_rows, len(rows)), txt("t226")),
    ]
    charts = "".join(
        chart_block(chart, caption, wide=True)
        for chart, caption in cards
        if chart
    )
    body = (
        f'<div class="topic-head"><a href="#temas" class="back-link">← Volver a temas</a></div>'
        f'<p class="eyebrow">{txt("t215")}</p><h1>{txt("t216")}</h1>'
        f'<p class="lead">{txt("t217")}</p>'
        f'<div class="charts">{charts}</div>'
        f'<p class="muted">{txt("t227")}</p>'
    )
    return topic_section("formacion", "Formación", body)


def build_calidad_section(wide: list[dict]) -> str:
    coverage: dict[str, str] = {}
    missing: dict[str, str] = {}
    cov_series, out_series = [], []
    for year in YEARS_CALIDAD:
        rows = [
            r for r in rows_for(wide, year)
            if r["situacion_laboral"] in ("trabaja", "trabajo_reciente")
        ]
        clean = sum(1 for r in rows if r["salary_usd_hour_clean_oficial"])
        outliers = sum(1 for r in rows if r["salary_flag"] == "outlier")
        cov = 100 * clean / len(rows) if rows else 0
        out = 100 * outliers / len(rows) if rows else 0
        cov_series.append(cov)
        out_series.append(out)
        coverage[year] = bar_chart(f"Cobertura y outliers — {year}", ["Cobertura", "Outliers"],
                                   [cov, out], value_fmt="{:.1f}%", max_value=100)
        keys = [
            ("edad", "Edad"), ("genero_h", "Género"), ("provincia_h", "Provincia"),
            ("nivel_educativo_h", "Educación"), ("relacion_trabajo_h", "Relación de trabajo"),
            ("area_principal_h", "Área principal"), ("seniority_h", "Seniority"),
            ("situacion_registro_h", "Registro"), ("conformidad_sueldo_1_5", "Conformidad"),
            ("salary_usd_hour_clean_oficial", "Salario"),
        ]
        labels, values = [], []
        for key, label in keys:
            miss = sum(1 for r in rows if r[key] in ("", None))
            labels.append(f"{label} ({miss}/{len(rows)})")
            values.append(100 * miss / len(rows) if rows else 0)
        missing[year] = h_bar_chart(f"Faltantes por variable — {year}", labels, values,
                                    color="#a78bfa", value_fmt="{:.1f}%", max_value=100)
    series = series_bar_chart("Cobertura y outliers por año", YEARS_CALIDAD,
                              [("Cobertura", cov_series, "#b6ff2e"), ("Outliers", out_series, "#ff2d9b")],
                              DEFAULT_YEAR, value_fmt="{:.1f}%", max_value=100)
    rows25 = [
        r for r in rows_for(wide, "2025")
        if r["situacion_laboral"] in ("trabaja", "trabajo_reciente")
    ]
    clean25 = sum(1 for r in rows25 if r["salary_usd_hour_clean_oficial"])
    out25 = sum(1 for r in rows25 if r["salary_flag"] == "outlier")
    body = (
        '<div class="topic-head"><h2>Calidad del dato</h2>' + year_control(YEARS_CALIDAD) + '</div>'
        '<p class="lead">Cobertura, outliers y faltantes sobre la base de análisis (quienes trabajan o trabajaron en los últimos 6 meses). Acá se concentra 2022b.</p>'
        + kpis([
            (pct(clean25, len(rows25)), "Cobertura salarial 2025"),
            (pct(out25, len(rows25)), "Outliers 2025"),
        ])
        + chart_block(year_panels(coverage, YEARS_CALIDAD, "2025"), "Cobertura de salario limpio y proporción de outliers.", wide=True)
        + chart_block(year_panels(missing, YEARS_CALIDAD, "2025"), "Porcentaje de valores faltantes por variable.", wide=True)
        + chart_block(series, "Serie 2022b-2025; el año elegido se resalta.", wide=True)
        + '<p class="muted">Base de análisis: 2022b 263, 2023 224, 2024 476, 2025 418 (situacion_laboral en trabaja o trabajo_reciente). '
        '2022b y 2023 tienen muchos outliers salariales porque parte de las respuestas cargó el mensual en el campo por hora.</p>'
    )
    return f'<section id="calidad-datos" class="quality-section" data-year-scope>{body}</section>'

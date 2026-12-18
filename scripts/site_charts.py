# -*- coding: utf-8 -*-
"""Gr?ficos SVG y helpers de layout del sitio."""
from __future__ import annotations

import math

from scripts import site_text
from scripts.site_config import DEFAULT_YEAR
from scripts.site_data import esc

split_tag = site_text.split_tag
txt = site_text.txt

def chart_tag_text(tag_id: str, width: int, y: int = 24) -> str:
    if not tag_id or not site_text.SHOW_TEXT_TAGS:
        return ""
    return f'<text x="{width-16}" y="{y}" text-anchor="end" class="chart-tag">tag {tag_id}</text>'


def bar_chart(title: str, labels: list[str], values: list[float | None], color="#b6ff2e",
              width=760, height=330, value_fmt="{:.0f}", max_value: float | None = None) -> str:
    tag_id, title_text = split_tag(title)
    label_lines = [str(label).split("\n") for label in labels]
    max_lines = max((len(lines) for lines in label_lines), default=1)
    left, right, top, bottom = 56, 24, 44, 56 + (max_lines - 1) * 14
    plot_w = width - left - right
    plot_h = height - top - bottom
    clean = [v for v in values if v is not None]
    max_v = max_value if max_value is not None else (max(clean) if clean and max(clean) > 0 else 1)
    n = max(len(values), 1)
    step = plot_w / n
    bar_w = step * 0.55
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title_text)}">',
        f'<text x="{left}" y="24" class="chart-title">{esc(title_text)}</text>',
        chart_tag_text(tag_id, width),
    ]
    for g in range(5):
        y = top + plot_h - plot_h * g / 4
        val = max_v * g / 4
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width-right}" y2="{y:.1f}" class="grid"/>')
        parts.append(f'<text x="{left-8}" y="{y+4:.1f}" text-anchor="end" class="axis">{value_fmt.format(val)}</text>')
    for idx, (label, value) in enumerate(zip(labels, values)):
        if value is None:
            continue
        h = plot_h * value / max_v if max_v else 0
        x = left + step * idx + (step - bar_w) / 2
        y = top + plot_h - h
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{h:.1f}" rx="4" fill="{color}"/>')
        parts.append(f'<text x="{x+bar_w/2:.1f}" y="{y-6:.1f}" text-anchor="middle" class="value">{value_fmt.format(value)}</text>')
        for line_idx, line in enumerate(label_lines[idx]):
            parts.append(
                f'<text x="{x+bar_w/2:.1f}" y="{height-bottom+22+line_idx*13:.1f}" '
                f'text-anchor="middle" class="label">{esc(line)}</text>'
            )
    parts.append("</svg>")
    return "".join(parts)


def h_bar_chart(title: str, labels: list[str], values: list[float], color="#b6ff2e",
                width=760, value_fmt="{:.0f}", max_value: float | None = None,
                left: int = 200) -> str:
    tag_id, title_text = split_tag(title)
    right, top, bottom = 56, 44, 20
    row_h = 34
    height = max(230, top + bottom + row_h * max(len(labels), 1))
    plot_w = width - left - right
    plot_h = height - top - bottom
    max_v = max_value if max_value is not None else (max(values) if values and max(values) > 0 else 1)
    n = max(len(values), 1)
    step = plot_h / n
    bar_h = step * 0.62
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title_text)}">',
        f'<text x="20" y="24" class="chart-title">{esc(title_text)}</text>',
        chart_tag_text(tag_id, width),
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top+plot_h}" class="grid"/>',
    ]
    for idx, (label, value) in enumerate(zip(labels, values)):
        y = top + step * idx + (step - bar_h) / 2
        w = plot_w * value / max_v if max_v else 0
        parts.append(f'<text x="{left-10}" y="{y+bar_h*0.7:.1f}" text-anchor="end" class="label">{esc(label)}</text>')
        parts.append(f'<rect x="{left}" y="{y:.1f}" width="{w:.1f}" height="{bar_h:.1f}" rx="4" fill="{color}"/>')
        parts.append(f'<text x="{left+w+8:.1f}" y="{y+bar_h*0.7:.1f}" class="value">{value_fmt.format(value)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def grouped_bar_chart(title: str, labels: list[str], series: list[tuple[str, list[float], str]],
                      width=760, height=330, value_fmt="{:.2f}", max_value: float | None = None) -> str:
    tag_id, title_text = split_tag(title)
    left, right, top, bottom = 56, 24, 44, 56
    plot_w = width - left - right
    plot_h = height - top - bottom
    all_values = [v for _, vals, _ in series for v in vals if v is not None]
    max_v = max_value if max_value is not None else (max(all_values) if all_values and max(all_values) > 0 else 1)
    n = max(len(labels), 1)
    step = plot_w / n
    bar_w = step * 0.7 / max(len(series), 1)
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title_text)}">',
        f'<text x="{left}" y="24" class="chart-title">{esc(title_text)}</text>',
        chart_tag_text(tag_id, width),
    ]
    for g in range(5):
        y = top + plot_h - plot_h * g / 4
        val = max_v * g / 4
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width-right}" y2="{y:.1f}" class="grid"/>')
        parts.append(f'<text x="{left-8}" y="{y+4:.1f}" text-anchor="end" class="axis">{value_fmt.format(val)}</text>')
    for s_idx, (name, values, color) in enumerate(series):
        for idx, value in enumerate(values):
            if value is None:
                continue
            h = plot_h * value / max_v if max_v else 0
            x = left + step * idx + (step - bar_w * len(series)) / 2 + s_idx * bar_w
            y = top + plot_h - h
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{h:.1f}" rx="3" fill="{color}"/>')
            parts.append(f'<text x="{x+bar_w/2:.1f}" y="{y-6:.1f}" text-anchor="middle" class="value">{value_fmt.format(value)}</text>')
        slot = min(170, (plot_w - 20) / max(len(series), 1))
        legend_x = width - right - slot * len(series) + s_idx * slot
        parts.append(f'<rect x="{legend_x:.1f}" y="12" width="12" height="12" rx="2" fill="{color}"/>')
        parts.append(f'<text x="{legend_x+16:.1f}" y="23" class="label">{esc(name)}</text>')
    for idx, label in enumerate(labels):
        parts.append(f'<text x="{left+step*idx+step/2:.1f}" y="{height-bottom+22}" text-anchor="middle" class="label">{esc(label)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def pie_chart(title: str, labels: list[str], values: list[float],
              colors: list[str], width=760, height=330, value_fmt="{:.1f}%") -> str:
    tag_id, title_text = split_tag(title)
    total = sum(v for v in values if v and v > 0)
    cx, cy, radius = 190, 185, 105
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title_text)}">',
        f'<text x="20" y="24" class="chart-title">{esc(title_text)}</text>',
        chart_tag_text(tag_id, width),
    ]
    start = -90.0
    for idx, (label, value, color) in enumerate(zip(labels, values, colors)):
        if not total or not value or value <= 0:
            continue
        frac = value / total
        if frac >= 0.9999:
            parts.append(f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="{color}"/>')
        else:
            end = start + 360.0 * frac
            x1 = cx + radius * math.cos(math.radians(start))
            y1 = cy + radius * math.sin(math.radians(start))
            x2 = cx + radius * math.cos(math.radians(end))
            y2 = cy + radius * math.sin(math.radians(end))
            large = 1 if (end - start) > 180 else 0
            parts.append(
                f'<path d="M {cx} {cy} L {x1:.1f} {y1:.1f} '
                f'A {radius} {radius} 0 {large} 1 {x2:.1f} {y2:.1f} Z" '
                f'fill="{color}" stroke="#1b0740" stroke-width="2"/>'
            )
            start = end
        lx, ly = 380, 105 + idx * 34
        parts.append(f'<rect x="{lx}" y="{ly-12}" width="14" height="14" rx="3" fill="{color}"/>')
        parts.append(f'<text x="{lx+22}" y="{ly}" class="label">{esc(label)}</text>')
        parts.append(
            f'<text x="{width-40}" y="{ly}" text-anchor="end" class="value">'
            f'{value_fmt.format(100 * value / total)}</text>'
        )
    parts.append("</svg>")
    return "".join(parts)


def grouped_h_bar_chart(title: str, labels: list[str],
                        series: list[tuple[str, list[float], str]],
                        width=760, value_fmt="{:.1f}%", max_value: float = 100,
                        left: int = 300) -> str:
    tag_id, title_text = split_tag(title)
    right, top, bottom = 56, 74, 20
    bar_h, bar_gap = 12, 3
    group_h = len(series) * (bar_h + bar_gap) - bar_gap
    row_h = group_h + 18
    height = max(230, top + bottom + row_h * max(len(labels), 1))
    plot_w = width - left - right
    plot_h = height - top - bottom
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title_text)}">',
        f'<text x="20" y="24" class="chart-title">{esc(title_text)}</text>',
        chart_tag_text(tag_id, width),
    ]
    for s_idx, (name, _, color) in enumerate(series):
        lx = 20 + s_idx * 135
        parts.append(f'<rect x="{lx}" y="40" width="11" height="11" rx="2" fill="{color}"/>')
        parts.append(f'<text x="{lx+15}" y="50" class="label">{esc(name)}</text>')
    for g in range(5):
        x = left + plot_w * g / 4
        parts.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{top+plot_h}" class="grid"/>')
    for idx, label in enumerate(labels):
        row_y = top + idx * row_h
        parts.append(
            f'<text x="{left-10}" y="{row_y+group_h/2+3:.1f}" text-anchor="end" '
            f'class="label">{esc(label)}</text>'
        )
        for s_idx, (_, values, color) in enumerate(series):
            val = values[idx] if idx < len(values) else 0
            w = plot_w * val / max_value if max_value else 0
            y = row_y + s_idx * (bar_h + bar_gap)
            parts.append(
                f'<rect x="{left}" y="{y:.1f}" width="{w:.1f}" height="{bar_h}" '
                f'rx="2" fill="{color}"/>'
            )
            parts.append(
                f'<text x="{left+w+5:.1f}" y="{y+bar_h-2:.1f}" class="value">'
                f'{value_fmt.format(val)}</text>'
            )
    parts.append("</svg>")
    return "".join(parts)


def series_bar_chart(title: str, years: list[str], series: list[tuple[str, list[float | None], str]],
                     selected_year: str, width=760, height=330, value_fmt="{:.2f}",
                     max_value: float | None = None, value_inside: bool = False,
                     highlight: bool = True) -> str:
    tag_id, title_text = split_tag(title)
    left, right, top, bottom = 56, 24, 44, 56
    plot_w = width - left - right
    plot_h = height - top - bottom
    all_values = [v for _, vals, _ in series for v in vals if v is not None]
    max_v = max_value if max_value is not None else (max(all_values) if all_values and max(all_values) > 0 else 1)
    n = max(len(years), 1)
    step = plot_w / n
    bar_w = step * 0.7 / max(len(series), 1)
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title_text)}">',
        f'<text x="{left}" y="24" class="chart-title">{esc(title_text)}</text>',
        chart_tag_text(tag_id, width),
    ]
    for g in range(5):
        y = top + plot_h - plot_h * g / 4
        val = max_v * g / 4
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width-right}" y2="{y:.1f}" class="grid"/>')
        parts.append(f'<text x="{left-8}" y="{y+4:.1f}" text-anchor="end" class="axis">{value_fmt.format(val)}</text>')
    for s_idx, (name, values, color) in enumerate(series):
        for idx, value in enumerate(values):
            if value is None:
                continue
            h = plot_h * value / max_v if max_v else 0
            x = left + step * idx + (step - bar_w * len(series)) / 2 + s_idx * bar_w
            y = top + plot_h - h
            year = years[idx]
            if highlight:
                selected = " is-series-selected" if year == selected_year else ""
                parts.append(
                    f'<rect data-series-year="{esc(year)}" class="series-bar{selected}" '
                    f'x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{h:.1f}" rx="3" fill="{color}"/>'
                )
            else:
                parts.append(
                    f'<rect class="series-bar is-flat" x="{x:.1f}" y="{y:.1f}" '
                    f'width="{bar_w:.1f}" height="{h:.1f}" rx="3" fill="{color}"/>'
                )
            if value_inside and h > 22:
                parts.append(
                    f'<text x="{x+bar_w/2:.1f}" y="{y+h/2+4:.1f}" text-anchor="middle" '
                    f'class="value value-inside">{value_fmt.format(value)}</text>'
                )
            elif not value_inside:
                parts.append(f'<text x="{x+bar_w/2:.1f}" y="{y-6:.1f}" text-anchor="middle" class="value">{value_fmt.format(value)}</text>')
        legend_x = width - right - 300 + (s_idx % 3) * 100
        legend_y = 12 + (s_idx // 3) * 16
        parts.append(f'<rect x="{legend_x}" y="{legend_y}" width="12" height="12" rx="2" fill="{color}"/>')
        parts.append(f'<text x="{legend_x+16}" y="{legend_y+9}" class="label">{esc(name)}</text>')
    for idx, year in enumerate(years):
        parts.append(f'<text x="{left+step*idx+step/2:.1f}" y="{height-bottom+22}" text-anchor="middle" class="label">{esc(year)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def stacked_h_bar_chart(title: str, labels: list[str], segments: list[tuple[str, list[float], str]],
                        width=760, value_fmt="{:.0f}%") -> str:
    tag_id, title_text = split_tag(title)
    left, right, top, bottom = 150, 24, 56, 16
    row_h = 34
    height = max(230, top + bottom + row_h * max(len(labels), 1))
    plot_w = width - left - right
    plot_h = height - top - bottom
    n = max(len(labels), 1)
    step = plot_h / n
    bar_h = step * 0.62
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title_text)}">',
        f'<text x="20" y="24" class="chart-title">{esc(title_text)}</text>',
        chart_tag_text(tag_id, width),
    ]
    legend_slot = min(92, 420 / max(len(segments), 1))
    legend_x = width - right - legend_slot * len(segments)
    for s_idx, (name, _, color) in enumerate(segments):
        lx = legend_x + s_idx * legend_slot
        parts.append(f'<rect x="{lx}" y="13" width="11" height="11" rx="2" fill="{color}"/>')
        parts.append(f'<text x="{lx+15}" y="23" class="label">{esc(name)}</text>')
    parts.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top+plot_h}" class="grid"/>')
    for idx, label in enumerate(labels):
        y = top + step * idx + (step - bar_h) / 2
        parts.append(f'<text x="{left-10}" y="{y+bar_h*0.7:.1f}" text-anchor="end" class="label">{esc(label)}</text>')
        x = left
        for name, values, color in segments:
            val = values[idx]
            w = plot_w * val / 100
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{bar_h:.1f}" fill="{color}"/>')
            if w > 40:
                parts.append(
                    f'<text x="{x+w/2:.1f}" y="{y+bar_h/2+4:.1f}" text-anchor="middle" '
                    f'class="stack-value">{value_fmt.format(val)}</text>'
                )
            x += w
    parts.append("</svg>")
    return "".join(parts)


def stacked_bar_chart(title: str, years: list[str], segments: list[tuple[str, list[float], str]],
                      width=760, height=360) -> str:
    tag_id, title_text = split_tag(title)
    left, right, top, bottom = 48, 24, 44, 56
    plot_w = width - left - right
    plot_h = height - top - bottom
    n = max(len(years), 1)
    step = plot_w / n
    bar_w = step * 0.55
    parts = [
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{esc(title_text)}">',
        f'<text x="{left}" y="24" class="chart-title">{esc(title_text)}</text>',
        chart_tag_text(tag_id, width),
    ]
    for g in range(5):
        y = top + plot_h - plot_h * g / 4
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width-right}" y2="{y:.1f}" class="grid"/>')
        parts.append(f'<text x="{left-8}" y="{y+4:.1f}" text-anchor="end" class="axis">{g*25}%</text>')
    for idx, year in enumerate(years):
        total = sum(s[1][idx] for s in segments) or 1
        x = left + step * idx + (step - bar_w) / 2
        y_cursor = top + plot_h
        for label, values, color in segments:
            val = values[idx]
            h = plot_h * val / total
            y_cursor -= h
            parts.append(f'<rect x="{x:.1f}" y="{y_cursor:.1f}" width="{bar_w:.1f}" height="{h:.1f}" fill="{color}"/>')
            if h > 22:
                parts.append(f'<text x="{x+bar_w/2:.1f}" y="{y_cursor+h/2+4:.1f}" text-anchor="middle" class="stack-value">{val:.0f}%</text>')
        parts.append(f'<text x="{x+bar_w/2:.1f}" y="{height-bottom+22}" text-anchor="middle" class="label">{esc(year)}</text>')
    lx = width - right - 300
    for i, (label, _, color) in enumerate(segments):
        y = 12 + (i // 3) * 16
        x = lx + (i % 3) * 100
        parts.append(f'<rect x="{x}" y="{y}" width="10" height="10" rx="2" fill="{color}"/>')
        parts.append(f'<text x="{x+14}" y="{y+9}" class="label">{esc(label)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def empty_chart(year: str) -> str:
    return (f'<div class="chart-empty"><strong>{txt("t041")}</strong>'
            f'<span>{txt("t042", year=esc(year))}</span></div>')


def year_panels(chart_map: dict[str, str | None], years: list[str], default: str = DEFAULT_YEAR) -> str:
    out = []
    for year in years:
        active = " is-active" if year == default else ""
        content = chart_map.get(year) or empty_chart(year)
        out.append(f'<div class="year-panel{active}" data-year-panel="{esc(year)}">{content}</div>')
    return "".join(out)


def year_control(years: list[str], default: str = DEFAULT_YEAR) -> str:
    buttons = ""
    for year in years:
        active = year == default
        buttons += (
            f'<button type="button" class="segmented-btn{" is-active" if active else ""}" '
            f'data-year-selector="{esc(year)}" aria-pressed="{"true" if active else "false"}">{esc(year)}</button>'
        )
    label = txt("t040")
    return f'<div class="year-control"><span class="year-label">{label}</span><div class="segmented" role="group" aria-label="Año">{buttons}</div></div>'


def method_note() -> str:
    return ""


def chart_block(content: str, caption: str = "", wide: bool = True) -> str:
    cls = "chart chart-wide" if wide else "chart"
    cap = f'<p class="muted">{caption}</p>' if caption else ""
    return f'<div class="{cls}">{content}{cap}</div>'


def kpi(value: str, label: str, note: str = "") -> str:
    note_html = f"<small>{note}</small>" if note else ""
    return f'<div class="kpi"><strong>{esc(value)}</strong><span>{label}</span>{note_html}</div>'


def kpis(items: list[tuple[str, str, str]]) -> str:
    return '<div class="kpis">' + "".join(kpi(*item) for item in items) + "</div>"

def topic_section(id: str, title: str, body: str) -> str:
    return f'<section id="{id}" class="topic-section" data-title="{esc(title)}" tabindex="-1">{body}</section>'

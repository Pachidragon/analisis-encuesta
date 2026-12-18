# -*- coding: utf-8 -*-
"""Lectura de CSV y helpers de datos/estad?stica/HTML."""
from __future__ import annotations

import csv
import html
import statistics
from pathlib import Path


def read_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def esc(value) -> str:
    return html.escape("" if value is None else str(value))


def pct(part: float | None, total: float | None) -> str:
    if part is None or not total:
        return "—"
    return f"{100 * part / total:.1f}%"


def med(values: list[float]) -> float | None:
    return statistics.median(values) if values else None


def q(values: list[float], p: float) -> float | None:
    if not values:
        return None
    s = sorted(values)
    k = (len(s) - 1) * p
    f = int(k)
    c = min(f + 1, len(s) - 1)
    if f == c:
        return s[f]
    return s[f] + (s[c] - s[f]) * (k - f)


def rows_for(wide: list[dict], year: str) -> list[dict]:
    return [r for r in wide if r["ola"] == year]


def muestra_2025(wide: list[dict]) -> list[dict]:
    """Muestra de análisis 2025: trabaja activamente o trabajo reciente (<=6 meses)."""
    return [
        r for r in wide
        if r["ola"] == "2025"
        and r["situacion_laboral"] in ("trabaja", "trabajo_reciente")
    ]


def salary_values(rows: list[dict], key: str = "salary_usd_hour_clean_oficial",
                  gender: str = "", seniority: str = "") -> list[float]:
    out = []
    for r in rows:
        if gender and r.get("genero_h") != gender:
            continue
        if seniority and r.get("seniority_h") != seniority:
            continue
        v = r.get(key)
        if v:
            out.append(float(v))
    return out


def agg_median(rows: list[dict], group_key: str, order: list[str],
               salary_key: str = "salary_usd_hour_clean_oficial", min_n: int = 5) -> list[tuple[str, int, float]]:
    groups: dict[str, list[float]] = {}
    for r in rows:
        g = r.get(group_key, "")
        v = r.get(salary_key, "")
        if not g or not v:
            continue
        groups.setdefault(g, []).append(float(v))
    items = [(g, len(v), statistics.median(v)) for g, v in groups.items() if len(v) >= min_n]
    items.sort(key=lambda x: order.index(x[0]) if x[0] in order else 99)
    return items


def share(rows: list[dict], key: str, value: str, valid: tuple[str, ...] | None = None) -> float | None:
    valid = valid or (value,)
    sub = [r for r in rows if r.get(key) in valid]
    if not sub:
        return None
    return 100 * sum(1 for r in sub if r[key] == value) / len(sub)


def violence_share_gender(rows: list[dict], gender: str) -> float | None:
    sub = [r for r in rows if r["genero_h"] == gender and r["violencia"] in ("true", "false")]
    if not sub:
        return None
    return 100 * sum(1 for r in sub if r["violencia"] == "true") / len(sub)


def distribution(rows: list[dict], key: str, order: list[str]) -> list[tuple[str, int, float]]:
    sub = [r for r in rows if r.get(key) in order]
    if not sub:
        return []
    return [(g, sum(1 for r in sub if r[key] == g), 100 * sum(1 for r in sub if r[key] == g) / len(sub))
            for g in order if any(r[key] == g for r in sub)]


def gender_group(row: dict) -> str:
    g = row.get("genero_h")
    if g in ("mujer_cis", "mujer_trans"):
        return "mujeres"
    if g in ("varon_cis", "varon_trans"):
        return "varones"
    if g == "no_binario":
        return "no_binario"
    return "otro"

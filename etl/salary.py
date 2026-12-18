# -*- coding: utf-8 -*-
"""Parseo de salarios y conversión a USD por hora.

Reglas:
- 2022a: mensual neto (o bruto) en ARS -> USD/hora con 160 h (full time) u 80 h (part time).
- 2022b: neto por hora en ARS.
- 2023: neto por hora en ARS.
- 2024: texto libre ("ARS 8300", "USD 9 /h", "20 euros/hora", etc.).
- 2025: texto libre + columna normalizada por el equipo (col. 60).
"""
from __future__ import annotations

import re

from .utils import is_blank, norm, to_float

CURRENCY_KEYS = {
    "USD": ["usd", "usdt", "u$", "us$", "dolar", "dólar", "estadounidense"],
    "EUR": ["eur", "euro"],
    "CAD": ["cad", "canadiense"],
    "ARS": ["ars", "peso", "argentino"],
    "Cripto": ["cripto", "crypto"],
}

MISSING_TEXTS = {
    "no respondio",
    "no respondi",
    "no respondo",
    "no cobro",
    "no percibo",
    "no tengo",
    "sin salario",
    "no aplica",
    "prefiero no",
}


def _currency_of(text: str) -> str:
    s = norm(text)
    for currency, keys in CURRENCY_KEYS.items():
        if any(k in s for k in keys):
            return currency
    return ""


def _period_of(text: str) -> str:
    s = norm(text)
    if "mensual" in s or "por mes" in s or "/mes" in s:
        return "month"
    if "diario" in s or "por dia" in s or "/dia" in s:
        return "day"
    return "hour"


def _numeric_token(text: str) -> float | None:
    m = re.search(r"\d+(?:[.,]\d+)*", text)
    if not m:
        return None
    return to_float(m.group(0))


def parse_salary_text(text: str, currency_hint: str = "") -> dict:
    """Devuelve monto, moneda, período y si la moneda fue inferida.

    `currency_hint` es la moneda principal declarada en otra pregunta de la ola.
    Se usa solo cuando el texto libre no trae moneda explícita.
    """
    raw = "" if text is None else str(text).strip()
    s = norm(raw)
    if not s or s in MISSING_TEXTS or s.startswith("no respond"):
        return {"amount": None, "currency": "", "period": "hour", "inferred_currency": False, "note": "vacio"}

    # Si hay varias monedas (ej. "34 CAD = 26 USD"), elegir el tramo de la moneda prioritaria.
    currency = _currency_of(s)
    segmento = s
    if "=" in s or ";" in s:
        partes = [p.strip() for p in re.split(r"[=;]", s) if p.strip()]
        for p in partes:
            if currency and _currency_of(p) == currency:
                segmento = p
                break
            if not currency and _numeric_token(p) is not None:
                segmento = p
                break

    amount = _numeric_token(segmento)
    if amount is None:
        return {"amount": None, "currency": currency, "period": "hour", "inferred_currency": False, "note": "sin_numero"}

    inferred = False
    if not currency:
        hint = currency_hint if currency_hint in {"ARS", "USD", "EUR"} else ""
        if hint:
            currency = hint
            inferred = True
        else:
            # Sin moneda explícita ni pista: magnitudes típicas.
            # < 500 se asume USD/hora; >= 500 se asume ARS/hora.
            currency = "USD" if amount < 500 else "ARS"
            inferred = True

    if currency == "Cripto" and "usdt" in s:
        currency = "USD"

    return {
        "amount": amount,
        "currency": currency,
        "period": _period_of(s),
        "inferred_currency": inferred,
        "note": "",
    }


def _hours(period: str, jornada: str = "") -> float:
    if period == "month":
        return 160.0
    if period == "day":
        return 8.0
    return 1.0


def _flag_for(usd: float | None, wave: str = "") -> str:
    if usd is None:
        return "missing"
    # Límites conservadores por ola. Los valores fuera se marcan, no se borran.
    maximo = {"2022a": 200.0, "2022b": 100.0, "2023": 100.0}.get(wave, 300.0)
    if usd < 0.5 or usd > maximo:
        return "outlier"
    return "ok"


def compute_salary(wave: str, row: list[str], col: dict, fx: dict, jornada: str = "", currency_hint: str = "") -> dict:
    """Devuelve columnas de salario para una fila, usando dólar oficial."""
    fx_of = fx.get("oficial")
    eur_usd = fx.get("eur_usd")

    out = {
        "salary_source": "",
        "salary_hours_assumed": False,
        "fx_oficial": fx_of,
        "eur_usd": eur_usd,
        "salary_usd_hour_oficial": None,
        "salary_usd_hour_clean_oficial": None,
        "salary_flag": "missing",
        "salary_usd_hour_equipo_2025": None,
    }

    if wave == "2022a":
        neto = to_float(row[col["salario_neto"]]) if col.get("salario_neto") is not None else None
        bruto = to_float(row[col["salario_bruto"]]) if col.get("salario_bruto") is not None else None
        if neto and neto > 0:
            amount, source = neto, "2022a_neto_mensual"
        elif bruto and bruto > 0:
            amount, source = bruto, "2022a_bruto_mensual"
        else:
            out["salary_flag"] = "missing"
            return out
        horas = 160.0 if jornada == "full_time" else 80.0 if jornada == "part_time" else 160.0
        out["salary_source"] = source
        out["salary_hours_assumed"] = jornada not in {"full_time", "part_time"}
        if not fx_of:
            out["salary_flag"] = "sin_fx"
            return out
        usd = amount / horas / fx_of
        out["salary_usd_hour_oficial"] = usd
        flag = _flag_for(usd, wave)
        out["salary_flag"] = flag
        if flag == "ok":
            out["salary_usd_hour_clean_oficial"] = usd
        return out

    if wave in {"2022b", "2023"}:
        key = "salario_hora"
        amount = to_float(row[col[key]]) if col.get(key) is not None else None
        if amount is None:
            out["salary_flag"] = "missing"
            return out
        if amount <= 0:
            out["salary_flag"] = "no_salario"
            return out
        out["salary_source"] = f"{wave}_hora_ars"
        if not fx_of:
            out["salary_flag"] = "sin_fx"
            return out
        usd = amount / fx_of
        out["salary_usd_hour_oficial"] = usd
        flag = _flag_for(usd, wave)
        out["salary_flag"] = flag
        if flag == "ok":
            out["salary_usd_hour_clean_oficial"] = usd
        return out

    # 2024 y 2025: texto libre.
    if wave == "2024":
        texto = row[col["salario_texto"]]
        source = "2024_texto"
    else:
        texto = row[col["salario_texto"]]
        source = "2025_texto"
        # Se conserva la columna normalizada por el equipo solo como referencia.
        out["salary_usd_hour_equipo_2025"] = _parse_equipo_usd(row[col["salario_usd_equipo"]])

    parsed = parse_salary_text(texto, currency_hint=currency_hint)
    amount = parsed["amount"]
    currency = parsed["currency"]

    if amount is None:
        out["salary_flag"] = "missing"
        out["salary_source"] = source
        return out
    if amount <= 0:
        out["salary_flag"] = "no_salario"
        out["salary_source"] = source
        return out

    out["salary_source"] = source
    out["salary_hours_assumed"] = parsed["period"] != "hour"
    if currency == "ARS":
        if not fx_of:
            out["salary_flag"] = "sin_fx"
            return out
        usd = amount / _hours(parsed["period"]) / fx_of
    elif currency == "USD":
        usd = amount / _hours(parsed["period"])
    elif currency == "EUR":
        if not eur_usd:
            out["salary_flag"] = "sin_fx"
            return out
        usd = amount * eur_usd / _hours(parsed["period"])
    elif currency in {"CAD", "Cripto"}:
        out["salary_flag"] = "moneda_no_soportada" if currency == "CAD" else "crypto_sin_monto"
        return out
    else:
        out["salary_flag"] = "unparseable"
        return out

    out["salary_usd_hour_oficial"] = usd
    flag = _flag_for(usd, wave)
    out["salary_flag"] = flag
    if flag == "ok":
        out["salary_usd_hour_clean_oficial"] = usd
    return out


def _parse_equipo_usd(value: str) -> float | None:
    """Parsea 'usd10,00', 'usd9,37', '#N/A', '#REF!'."""
    if is_blank(value):
        return None
    s = str(value).strip().lower()
    if s.startswith("#"):
        return None
    m = re.search(r"usd\s*([\d.,]+)", s)
    if m:
        return to_float(m.group(1))
    return to_float(s)

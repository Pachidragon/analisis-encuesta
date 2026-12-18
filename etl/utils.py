# -*- coding: utf-8 -*-
"""Utilidades de lectura y normalización."""
from __future__ import annotations

import csv
import hashlib
import re
import unicodedata
from datetime import datetime
from pathlib import Path

from . import config


def sha256_file(path: Path | str) -> str:
    """SHA-256 del archivo con fin de línea normalizado a LF.

    El hash no depende de si el archivo está en CRLF (Windows) o LF (Linux/CI).
    """
    data = Path(path).read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def read_csv(path: Path) -> list[list[str]]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [row for row in csv.reader(f)]


def find_raw_files() -> dict[str, Path]:
    files = sorted(config.RAW_DIR.glob("*.csv"))
    found: dict[str, Path] = {}
    for wave, marker in config.WAVE_FILE_MARKERS.items():
        match = [p for p in files if marker in p.name]
        if len(match) == 1:
            found[wave] = match[0]
            continue
        # "2023" también aparece en otros nombres; priorizar el nombre exacto.
        exact = [p for p in match if marker in p.name and "2023" in p.name]
        if len(exact) == 1:
            found[wave] = exact[0]
    faltan = [w for w in config.WAVES if w not in found]
    if faltan:
        raise FileNotFoundError(f"No se encontraron archivos para: {faltan}")
    return found


def norm(value: str | None) -> str:
    """Minúsculas, sin acentos, espacios colapsados."""
    if value is None:
        return ""
    s = str(value).replace("\xa0", " ").strip().lower()
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = re.sub(r"\s+", " ", s)
    return s


def is_blank(value: str | None) -> bool:
    return value is None or str(value).strip() == ""


def get(row: list[str], idx: int | None) -> str:
    if idx is None or idx < 0 or idx >= len(row):
        return ""
    return row[idx].strip()


def to_float(value: str | None) -> float | None:
    """Convierte un número en formato argentino o internacional."""
    if is_blank(value):
        return None
    s = str(value).strip().replace(" ", "").replace("\xa0", "")
    s = s.replace("$", "").replace("U$", "").replace("u$", "")
    s = s.replace("ARS", "").replace("ars", "").replace("USD", "").replace("usd", "")
    s = s.replace("EUR", "").replace("eur", "").replace("USDT", "").replace("usdt", "")
    s = re.sub(r"[^0-9,.\-]", "", s)
    if s in ("", "-", ".", ","):
        return None
    negativo = s.startswith("-")
    s = s.lstrip("-")

    if "." in s and "," in s:
        if s.rfind(",") > s.rfind("."):
            s = s.replace(".", "").replace(",", ".")
        else:
            s = s.replace(",", "")
    elif "," in s:
        if s.count(",") > 1:
            s = s.replace(",", "")
        else:
            antes, despues = s.split(",", 1)
            if len(despues) == 3 and len(antes) >= 1 and (len(antes) > 1 or antes != "0"):
                s = antes + despues
            else:
                s = antes + "." + despues
    elif "." in s:
        if s.count(".") > 1:
            s = s.replace(".", "")
        else:
            antes, despues = s.split(".", 1)
            if len(despues) == 3 and len(antes) >= 1:
                s = antes + despues
    try:
        n = float(s)
    except ValueError:
        return None
    return -n if negativo else n


def first_number(value: str | None) -> float | None:
    if is_blank(value):
        return None
    m = re.search(r"-?\d+(?:[.,]\d+)?", str(value))
    if not m:
        return None
    return to_float(m.group(0))


def first_int(value: str | None) -> int | None:
    n = first_number(value)
    return int(n) if n is not None else None


def parse_age(value: str | None) -> int | None:
    n = first_int(value)
    if n is None or n < 14 or n > 100:
        return None
    return n


def parse_experience(value: str | None) -> float | None:
    n = first_number(value)
    if n is None or n < 0 or n > 60:
        return None
    return n


def grupo_etario(edad: int | None) -> str:
    if edad is None:
        return ""
    if edad < 25:
        return "<25"
    if edad < 30:
        return "25-29"
    if edad < 35:
        return "30-34"
    if edad < 40:
        return "35-39"
    if edad < 45:
        return "40-44"
    return "45+"


def parse_timestamp(value: str | None) -> datetime | None:
    if is_blank(value):
        return None
    s = str(value).strip()
    formatos = [
        "%d/%m/%Y %H:%M:%S",
        "%d/%m/%Y %H:%M",
        "%d/%m/%Y",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d",
    ]
    for fmt in formatos:
        try:
            return datetime.strptime(s, fmt)
        except ValueError:
            continue
    return None


def yes_no(value: str | None) -> bool | None:
    s = norm(value)
    if s in {"si", "sí", "s", "yes", "true", "1"}:
        return True
    if s in {"no", "n", "false", "0"}:
        return False
    return None


def fmt_number(value: float | None, decimals: int = 4) -> str:
    if value is None:
        return ""
    return f"{value:.{decimals}f}".rstrip("0").rstrip(".")


def csv_value(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float):
        return fmt_number(value)
    return value

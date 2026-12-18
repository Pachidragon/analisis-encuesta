# -*- coding: utf-8 -*-
"""Períodos de cada ola y carga de tipos de cambio."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

from . import config, utils


def wave_periods(files: dict[str, Path]) -> dict[str, tuple[date, date]]:
    periodos: dict[str, tuple[date, date]] = {}
    for wave, path in files.items():
        rows = utils.read_csv(path)[1:]
        idx = config.COL[wave]["timestamp"]
        fechas = []
        for row in rows:
            dt = utils.parse_timestamp(utils.get(row, idx))
            if dt is not None:
                fechas.append(dt.date())
        if not fechas:
            raise ValueError(f"No se pudieron leer timestamps de {wave}")
        periodos[wave] = (min(fechas), max(fechas))
    return periodos


def load_fx() -> dict[str, dict]:
    path = config.DATA_DIR / "tipo_cambio.csv"
    if not path.exists():
        raise FileNotFoundError(
            "Falta data/tipo_cambio.csv. Correr: python scripts/fetch_fx.py"
        )
    out: dict[str, dict] = {}
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            out[row["ola"]] = {
                "oficial": float(row["oficial_venta_prom"]),
                "eur_usd": float(row["eur_usd_prom"]),
                "periodo_inicio": row["periodo_inicio"],
                "periodo_fin": row["periodo_fin"],
            }
    return out

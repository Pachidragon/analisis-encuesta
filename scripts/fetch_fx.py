# -*- coding: utf-8 -*-
"""Descarga y consolida tipos de cambio para cada ola.

Fuentes:
- Dólar oficial: https://api.argentinadatos.com/v1/cotizaciones/dolares/
- EUR/USD: https://api.frankfurter.app/

Genera:
- data/tipo_cambio_diario.csv
- data/tipo_cambio.csv
"""
from __future__ import annotations

import csv
import json
import statistics
import sys
import urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from etl import __version__, config, utils  # noqa: E402
from etl.fx import wave_periods  # noqa: E402

OFICIAL_URL = "https://api.argentinadatos.com/v1/cotizaciones/dolares/oficial"


def eur_url(inicio: date, fin: date) -> str:
    return f"https://api.frankfurter.app/{inicio.isoformat()}..{fin.isoformat()}?from=EUR&to=USD"


def fetch_json(url: str):
    req = urllib.request.Request(url, headers={"User-Agent": f"encuesta-wigar-etl/{__version__}"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_iso(value: str) -> date:
    return date.fromisoformat(value)


def main() -> None:
    files = utils.find_raw_files()
    periodos = wave_periods(files)
    inicio = min(p[0] for p in periodos.values())
    fin = max(p[1] for p in periodos.values())
    eur_fin = max(fin, date.today())

    print("Descargando dólar oficial…")
    oficial = {
        parse_iso(row["fecha"]): float(row["venta"])
        for row in fetch_json(OFICIAL_URL)
        if row.get("venta")
    }
    print(f"  {len(oficial)} días")
    print("Descargando EUR/USD…")
    eur_data = fetch_json(eur_url(inicio, eur_fin))
    eur = {
        parse_iso(k): float(v["USD"])
        for k, v in eur_data["rates"].items()
    }
    print(f"  {len(eur)} días")

    config.DATA_DIR.mkdir(exist_ok=True)
    diario_path = config.DATA_DIR / "tipo_cambio_diario.csv"
    fechas = sorted(set(oficial) | set(eur))
    with open(diario_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["fecha", "oficial_venta", "eur_usd"])
        writer.writeheader()
        for d in fechas:
            if d < inicio or d > fin:
                continue
            writer.writerow({
                "fecha": d.isoformat(),
                "oficial_venta": oficial.get(d, ""),
                "eur_usd": eur.get(d, ""),
            })

    resumen_path = config.DATA_DIR / "tipo_cambio.csv"
    with open(resumen_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "ola", "periodo_inicio", "periodo_fin",
            "dias_oficial", "dias_eur",
            "oficial_venta_prom", "eur_usd_prom",
            "fuente_oficial", "fuente_eur",
        ])
        writer.writeheader()
        for wave in config.WAVES:
            start, end = periodos[wave]
            of = [v for d, v in oficial.items() if start <= d <= end]
            eu = [v for d, v in eur.items() if start <= d <= end]
            if not of or not eu:
                raise RuntimeError(f"Faltan cotizaciones para {wave}: of={len(of)} eur={len(eu)}")
            writer.writerow({
                "ola": wave,
                "periodo_inicio": start.isoformat(),
                "periodo_fin": end.isoformat(),
                "dias_oficial": len(of),
                "dias_eur": len(eu),
                "oficial_venta_prom": f"{statistics.fmean(of):.4f}",
                "eur_usd_prom": f"{statistics.fmean(eu):.4f}",
                "fuente_oficial": OFICIAL_URL,
                "fuente_eur": "https://api.frankfurter.app/",
            })
            print(f"  {wave}: {start} a {end} | oficial {statistics.fmean(of):.2f} | EUR/USD {statistics.fmean(eu):.4f}")

    print(f"OK: {diario_path} y {resumen_path}")


if __name__ == "__main__":
    main()

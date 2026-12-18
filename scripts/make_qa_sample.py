# -*- coding: utf-8 -*-
"""Genera una muestra interna para revisar el parseo de salarios a mano.

El archivo va a internal/, que está en .gitignore.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from etl import config, utils  # noqa: E402


def main() -> None:
    files = utils.find_raw_files()
    wide = {
        (r["ola"], r["resp_id"]): r
        for r in csv.DictReader(open(config.DATA_DIR / "encuesta_wigar_wide.csv", encoding="utf-8", newline=""))
    }
    out_dir = config.BASE / "internal"
    out_dir.mkdir(exist_ok=True)
    rows = []
    for wave in ("2024", "2025"):
        data = utils.read_csv(files[wave])[1:]
        col = config.COL[wave]
        candidatos = []
        for i, raw in enumerate(data, start=1):
            texto = utils.get(raw, col["salario_texto"])
            if not texto:
                continue
            resp_id = f"{wave}-{i:04d}"
            w = wide.get((wave, resp_id))
            if not w:
                continue
            candidatos.append({
                "resp_id": resp_id,
                "ola": wave,
                "moneda": w["moneda"],
                "texto_salario": texto,
                "salary_source": w["salary_source"],
                "salary_usd_hour_oficial": w["salary_usd_hour_oficial"],
                "salary_flag": w["salary_flag"],
                "revision_manual": "",
                "comentario": "",
            })
        # Muestra espaciada y determinística.
        if candidatos:
            paso = max(len(candidatos) // 15, 1)
            rows.extend(candidatos[::paso][:15])

    path = out_dir / "muestra_salarios.csv"
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"OK: {path} ({len(rows)} filas)")


if __name__ == "__main__":
    main()

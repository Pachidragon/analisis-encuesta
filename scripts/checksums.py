# -*- coding: utf-8 -*-
"""Verifica los hashes guardados en data/provenance.json.

Uso:
    python scripts/checksums.py
    python scripts/checksums.py --check
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from etl import config  # noqa: E402


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    check = "--check" in sys.argv
    provenance_path = config.DATA_DIR / "provenance.json"
    if not provenance_path.exists():
        print("Falta data/provenance.json. Correr python -m etl.run_all")
        return 1
    data = json.loads(provenance_path.read_text(encoding="utf-8"))
    errores = 0

    print("Salidas:")
    for item in data.get("outputs", []):
        path = config.DATA_DIR / item["file"]
        if not path.exists():
            print(f"  FALTA  {item['file']}")
            errores += 1
            continue
        actual = sha256(path)
        ok = actual == item["sha256"]
        print(f"  {'OK    ' if ok else 'CAMBIA'} {item['file']}")
        if not ok:
            errores += 1

    print("Fuentes crudas:")
    for item in data.get("source_files", []):
        path = config.RAW_DIR / item["file"]
        if not path.exists():
            print(f"  skip   {item['file']} (no publicado)")
            continue
        actual = sha256(path)
        ok = actual == item["sha256"]
        print(f"  {'OK    ' if ok else 'CAMBIA'} {item['file']}")
        if not ok:
            errores += 1

    if errores:
        print(f"\n{errores} problema(s).")
        return 1 if check else 0
    print("\nTodo coincide.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

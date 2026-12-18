# -*- coding: utf-8 -*-
"""Textos editables (textos.md) y placeholders."""
from __future__ import annotations

import re
from pathlib import Path

from scripts.site_data import muestra_2025

# ---------------------------------------------------------------------------
# Textos editables
# ---------------------------------------------------------------------------

TEXTOS_PATH = Path(__file__).resolve().parent.parent / "textos.md"
TAG_PREFIX = re.compile(r"^tag\s+(\d+)\s*·\s*(.*)$", re.S)
SHOW_TEXT_TAGS = False  # oculto los chips "tag NNN" por el momento


def load_textos(path: Path = TEXTOS_PATH) -> dict[str, str]:
    """Lee textos.md: bloques `### tNNN` con una o más líneas de texto."""
    entries: dict[str, list[str]] = {}
    key: str | None = None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^###\s+(t\d+)\s*$", line.strip())
        if m:
            key = m.group(1)
            entries[key] = []
            continue
        if key is None:
            continue
        stripped = line.strip()
        if stripped:
            entries[key].append(stripped)
        elif entries[key]:
            key = None
    return {k: "\n".join(v).strip() for k, v in entries.items()}


TEXTOS = load_textos()
TEXT_DEFAULTS: dict[str, str] = {}


def set_text_context(wide: list[dict]) -> None:
    """Valores por defecto para placeholders de textos.md calculados desde los datos."""
    sample = muestra_2025(wide)
    TEXT_DEFAULTS.update({
        "n": str(len(sample)),
        "n_trabaja": str(sum(1 for r in sample if r["situacion_laboral"] == "trabaja")),
        "n_reciente": str(sum(1 for r in sample if r["situacion_laboral"] == "trabajo_reciente")),
        "total_2025": str(sum(1 for r in wide if r["ola"] == "2025")),
    })


def _texto(key: str, **kw) -> str:
    if key not in TEXTOS:
        raise KeyError(f"Falta {key} en {TEXTOS_PATH.name}")
    raw = TEXTOS[key]
    context = {**TEXT_DEFAULTS, **{name: str(value) for name, value in kw.items()}}
    for name, value in context.items():
        raw = raw.replace("{" + name + "}", value)
    return raw


def split_tag(raw: str) -> tuple[str, str]:
    m = TAG_PREFIX.match(raw)
    return (m.group(1), m.group(2)) if m else ("", raw)


def txt(key: str, **kw) -> str:
    """Texto para HTML: agrega el chip visible cuando el tag sigue en textos.md."""
    tag_id, body = split_tag(_texto(key, **kw))
    if tag_id and SHOW_TEXT_TAGS:
        return f'<span class="txt-tag">tag {tag_id}</span> {body}'
    return body


def plain(key: str, **kw) -> str:
    """Texto plano para JS/atributos: sin chip y sin el prefijo de tag."""
    return split_tag(_texto(key, **kw))[1]


def chart_text(key: str, **kw) -> str:
    """Texto para SVG: el chart separa el prefijo `tag NNN ·` y lo dibuja aparte."""
    return _texto(key, **kw)

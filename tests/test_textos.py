# -*- coding: utf-8 -*-
"""Tests del sistema de textos editables (textos.md)."""
import re
import unittest

from etl import config
from scripts import build_site as site
from scripts import site_text


class TestTextos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = (config.DOCS_DIR / "index.html").read_text(encoding="utf-8")
        cls.md = site.TEXTOS_PATH.read_text(encoding="utf-8")
        cls.src = "\n".join(
            path.read_text(encoding="utf-8")
            for path in sorted((config.BASE / "scripts").glob("*.py"))
        )

    def test_archivo(self):
        self.assertTrue(site.TEXTOS_PATH.exists(), "falta textos.md")
        self.assertGreater(len(site.TEXTOS), 100)

    def test_tags_unicos(self):
        tags = re.findall(r"^tag (\d+) ·", self.md, re.M)
        self.assertEqual(len(tags), len(set(tags)), "hay tags repetidos")
        for tag in tags:
            self.assertEqual(len(tag), 3, f"tag {tag} no tiene 3 dígitos")

    def test_tag_coincide_con_clave(self):
        for key, value in site.TEXTOS.items():
            m = re.match(r"^tag (\d+) ·", value)
            if m:
                self.assertEqual(m.group(1), key[1:], f"{key} no coincide con su tag")

    def test_todas_las_claves_se_usan(self):
        used = set(re.findall(r'(?:txt|chart_text|_texto|plain)\(\s*"(t\d+)"', self.src))
        used |= set(re.findall(r'"text": "(t\d+)"', self.src))
        self.assertEqual(sorted(set(site.TEXTOS) - used), [])

    def test_tags_ocultos_por_defecto(self):
        site.TEXTOS["t998"] = "tag 001 · Texto de prueba"
        try:
            self.assertEqual(site.txt("t998"), "Texto de prueba")
        finally:
            site.TEXTOS.pop("t998", None)
        chart = site.bar_chart("tag 001 · Prueba", ["A"], [1])
        self.assertNotIn("chart-tag", chart)
        self.assertNotIn("txt-tag", self.index)
        self.assertNotIn("chart-tag", self.index)

    def test_chip_visible_si_se_activa(self):
        previous = site_text.SHOW_TEXT_TAGS
        site_text.SHOW_TEXT_TAGS = True
        site.TEXTOS["t998"] = "tag 001 · Texto de prueba"
        try:
            self.assertIn('class="txt-tag">tag 001', site.txt("t998"))
            chart = site.bar_chart("tag 001 · Prueba", ["A"], [1])
            self.assertIn('class="chart-tag">tag 001', chart)
        finally:
            site.TEXTOS.pop("t998", None)
            site_text.SHOW_TEXT_TAGS = previous

    def test_sin_tags_en_titulos_svg(self):
        self.assertNotIn('class="chart-title">tag ', self.index)

    def test_sin_placeholders(self):
        visible = re.sub(r'<script type="application/json".*?</script>', "", self.index, flags=re.S)
        for name in ["{year}", "{salary}", "{gap}", "{violence}", "{arte}",
                     "{desarrollo}", "{community}", "{total}", "{version}", "{repo}",
                     "{temas}", "{area}", "{n}", "{n_trabaja}", "{n_reciente}",
                     "{total_2025}", "{filtro}"]:
            self.assertNotIn(name, visible, name)

    def test_borrar_tag_quita_chip(self):
        self.assertEqual(site.split_tag("tag 123 · Hola"), ("123", "Hola"))
        self.assertEqual(site.split_tag("Hola"), ("", "Hola"))

    def test_txt_sin_tag(self):
        site.TEXTOS["t999"] = "tag 999 · Texto de prueba"
        try:
            self.assertEqual(site.txt("t999"), "Texto de prueba")
            site.TEXTOS["t999"] = "Texto de prueba"
            self.assertEqual(site.txt("t999"), "Texto de prueba")
        finally:
            site.TEXTOS.pop("t999", None)


if __name__ == "__main__":
    unittest.main()

# -*- coding: utf-8 -*-
"""Tests del explorador de cruces (JSON derivado, página y acceso desde el Tablero)."""
import csv
import json
import re
import unittest
from pathlib import Path

from etl import config

DATA_JSON = config.DOCS_DIR / "data" / "explorador.json"
DATA_JS = config.DOCS_DIR / "assets" / "explorador-data.js"
INDEX = config.DOCS_DIR / "index.html"
EXPLORER = config.DOCS_DIR / "explorador.html"
JS = config.DOCS_DIR / "assets" / "explorador.js"
APP_JS = config.DOCS_DIR / "assets" / "app.js"


def read_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class TestExplorador(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw_text = DATA_JSON.read_text(encoding="utf-8")
        cls.data = json.loads(cls.raw_text)
        cls.index = INDEX.read_text(encoding="utf-8")
        cls.explorer = EXPLORER.read_text(encoding="utf-8")
        cls.js = JS.read_text(encoding="utf-8")
        cls.data_js = DATA_JS.read_text(encoding="utf-8")
        cls.app_js = APP_JS.read_text(encoding="utf-8")
        cls.wide = read_csv(config.DATA_DIR / "encuesta_wigar_wide.csv")
        cls.fields = cls.data["fields"]

    def test_json_existe_y_forma(self):
        self.assertTrue(DATA_JSON.exists())
        self.assertEqual(self.data["years"], ["2023", "2024", "2025"])
        self.assertEqual(len(self.data["rows"]), 1340)
        self.assertEqual(len(self.data["variables"]), 26)
        self.assertEqual(self.data["fields"][:2], ["ola", "trabaja_industria"])

    def test_sin_datos_sensibles(self):
        self.assertNotIn("resp_id", self.raw_text)
        self.assertNotIn("salary_usd_hour", self.raw_text)
        self.assertNotIn("@", self.raw_text)

    def test_variables_esperadas(self):
        keys = {v["key"] for v in self.data["variables"]}
        for key in ["genero_h", "grupo_etario", "provincia_h", "nivel_educativo_h",
                    "estado_formacion_vj_h",
                    "relacion_trabajo_h", "jornada_h", "presencialidad_h", "area_principal_h",
                    "seniority_h", "situacion_registro_h", "tipo_contrato_h", "multiempleo",
                    "salary_band", "conformidad_sueldo_1_5", "equidad_salarial_h",
                    "obra_social_h", "tiene_beneficios", "violencia", "protocolo_genero_h",
                    "conciliacion_dificil", "liderazgo_genero_h", "comunidad", "game_jam_h",
                    "juegos_publicados_h", "ingresos_publicacion_h"]:
            self.assertIn(key, keys)

    def test_valores_en_catalogo(self):
        for var in self.data["variables"]:
            idx = self.fields.index(var["key"])
            allowed = {code for code, _ in var["values"]}
            seen = {row[idx] for row in self.data["rows"] if row[idx] is not None}
            self.assertTrue(seen <= allowed, var["key"])

    def test_etiquetas_de_variables(self):
        labels = {v["key"]: v["label"] for v in self.data["variables"]}
        self.assertEqual(labels["genero_h"], "Género")
        self.assertEqual(labels["salary_band"], "Tramos de salario")
        self.assertEqual(labels["provincia_h"], "Provincia")
        gender_values = dict(next(v for v in self.data["variables"] if v["key"] == "genero_h")["values"])
        self.assertEqual(gender_values["mujer_cis"], "Mujer cis")
        salary_values = dict(next(v for v in self.data["variables"] if v["key"] == "salary_band")["values"])
        self.assertIn("sin_dato", salary_values)
        self.assertIn("b20", salary_values)

    def test_cruce_referencia_2025(self):
        yi = self.fields.index("genero_h")
        xi = self.fields.index("seniority_h")
        expected: dict[tuple[str, str], int] = {}
        for row in self.wide:
            if row["ola"] != "2025" or row["trabaja_industria"] != "true":
                continue
            if not row["genero_h"] or not row["seniority_h"]:
                continue
            key = (row["genero_h"], row["seniority_h"])
            expected[key] = expected.get(key, 0) + 1
        got: dict[tuple[str, str], int] = {}
        for row in self.data["rows"]:
            if row[0] != "2025" or row[1] != "true":
                continue
            if row[yi] is None or row[xi] is None:
                continue
            key = (row[yi], row[xi])
            got[key] = got.get(key, 0) + 1
        self.assertEqual(got, expected)
        self.assertGreater(sum(got.values()), 300)

    def test_tramos_de_salario(self):
        idx = self.fields.index("salary_band")
        rows = [r for r in self.data["rows"] if r[0] == "2025"]
        bands = {r[idx] for r in rows}
        self.assertTrue(bands <= {"sin_dato", "lt5", "b5_10", "b10_20", "b20"})
        self.assertIn("sin_dato", bands)

    def test_data_js_coincide_con_json(self):
        self.assertTrue(DATA_JS.exists())
        m = re.match(r"^window\.WIGAR_EXPLORADOR = (.*);\s*$", self.data_js, re.S)
        self.assertIsNotNone(m, "formato inesperado de explorador-data.js")
        self.assertEqual(json.loads(m.group(1)), self.data)

    def test_acceso_desde_el_tablero(self):
        self.assertIn('id="explorador"', self.index)
        self.assertIn('class="explorador-teaser"', self.index)
        self.assertIn('href="explorador.html"', self.index)
        self.assertIn('target="_blank"', self.index)
        self.assertGreater(self.index.index("topic-grid"), 0)
        self.assertLess(self.index.index('class="topic-grid"'), self.index.index('id="explorador"'))
        self.assertLess(self.index.index('id="explorador"'), self.index.index("Más allá de los datos"))
        self.assertIn("Explorador de variables", self.index)
        self.assertNotIn("Explorador de cruces", self.index)
        self.assertNotIn("data-expl-y", self.index)
        self.assertNotIn("explorador.js", self.index)

    def test_pagina_explorador(self):
        self.assertTrue(EXPLORER.exists())
        self.assertIn("Explorador de variables · Encuesta WIGAR", self.explorer)
        self.assertIn("Combinaciones sugeridas", self.explorer)
        self.assertNotIn("Explorador de cruces", self.explorer)
        self.assertNotIn("Cruces sugeridos", self.explorer)
        self.assertIn('id="explorador"', self.explorer)
        self.assertIn('data-explorador', self.explorer)
        self.assertIn("explorador-data.js", self.explorer)
        self.assertIn("explorador.js", self.explorer)
        self.assertIn("app.js", self.explorer)
        self.assertIn('href="index.html#temas"', self.explorer)
        self.assertIn('id="global-controls"', self.explorer)
        self.assertIn('data-year-selector="2023"', self.explorer)
        self.assertIn('data-year-selector="2025"', self.explorer)

    def test_controles_y_metricas(self):
        for needle in ["data-expl-y", "data-expl-x", "data-expl-swap", "data-expl-metric",
                       "data-expl-reset", "data-expl-table", 'id="explorador-config"',
                       "expl-arrow", "expl-arrow-down"]:
            self.assertIn(needle, self.explorer)
        for needle in ['data-expl-metric="row"', 'data-expl-metric="col"',
                       'data-expl-preset-y="genero_h"', 'data-expl-preset-x="seniority_h"']:
            self.assertIn(needle, self.explorer)
        self.assertEqual(self.explorer.count("data-expl-preset-y="), 5)
        for removed in ["data-expl-metric=\"count\"", "data-expl-download",
                        "data-expl-industria", "Recuento", "Descargar CSV"]:
            self.assertNotIn(removed, self.explorer)

    def test_cruces_sugeridos(self):
        for pair in [("seniority_h",), ("violencia",), ("estado_formacion_vj_h",),
                     ("area_principal_h",), ("equidad_salarial_h",)]:
            self.assertIn(f'data-expl-preset-x="{pair[0]}"', self.explorer)
        self.assertNotIn('data-expl-preset-x="game_jam_h"', self.explorer)
        self.assertNotIn('data-expl-preset-x="salary_band"', self.explorer)

    def test_config_embebida(self):
        start = self.explorer.index('id="explorador-config">') + len('id="explorador-config">')
        end = self.explorer.index("</script>", start)
        cfg = json.loads(self.explorer[start:end])
        self.assertEqual(cfg["src"], "data/explorador.json")
        self.assertEqual(cfg["default"], ["genero_h", "seniority_h"])
        self.assertIn("note", cfg["i18n"])
        self.assertIn("total", cfg["i18n"])
        self.assertNotIn("allResponses", cfg["i18n"])

    def test_js_explorador(self):
        for needle in ["WIGAR_EXPLORADOR", "fetch(cfg.src)", "IntersectionObserver", "yearchange",
                       "data-expl-metric", "expl-low", "expl-total", "100%", "r[1] === 'true'"]:
            self.assertIn(needle, self.js)
        self.assertNotIn("downloadCsv", self.js)
        self.assertNotIn("data-expl-industria", self.js)
        self.assertNotIn("'count'", self.js)

    def test_estado_formacion_vj(self):
        var = next(v for v in self.data["variables"] if v["key"] == "estado_formacion_vj_h")
        self.assertEqual(var["label"], "Estado de la formación de grado en videojuegos")
        codes = [code for code, _ in var["values"]]
        for code in ["completa", "en_curso", "interrumpida", "no_aplica"]:
            self.assertIn(code, codes)

    def test_app_js_dispara_yearchange(self):
        self.assertIn("yearchange", self.app_js)
        self.assertIn("document.getElementById('temas')", self.app_js)


if __name__ == "__main__":
    unittest.main()

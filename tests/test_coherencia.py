# -*- coding: utf-8 -*-
"""Tests de coherencia entre versión, datos, QA, provenance y sitio."""
import csv
import json
import unittest
from pathlib import Path

from etl import __version__, config, run_all
from etl.utils import sha256_file as sha256
from scripts import build_site as site


def load_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class TestVersion(unittest.TestCase):
    def test_fuente_unica(self):
        self.assertEqual(run_all.VERSION, __version__)
        self.assertEqual(site.VERSION, __version__)

    def test_archivos_de_version(self):
        base = config.BASE
        pyproject = (base / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn(f'version = "{__version__}"', pyproject)
        citation = (base / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn(f"version: {__version__}", citation)
        datapackage = json.loads((base / "datapackage.json").read_text(encoding="utf-8"))
        self.assertEqual(datapackage["version"], __version__)
        schema = json.loads((config.DATA_DIR / "schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["version"], __version__)
        provenance = json.loads((config.DATA_DIR / "provenance.json").read_text(encoding="utf-8"))
        self.assertEqual(provenance["dataset_version"], __version__)
        changelog = (base / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn(f"## [{__version__}]", changelog)
        readme = (base / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"`v{__version__}`", readme)


class TestCifras(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.wide = load_csv(config.DATA_DIR / "encuesta_wigar_wide.csv")
        cls.long = load_csv(config.DATA_DIR / "encuesta_wigar_multiselect.csv")
        cls.qa = (config.QA_DIR / "reporte_calidad.md").read_text(encoding="utf-8")
        cls.datasets = (config.DOCS_DIR / "datasets.html").read_text(encoding="utf-8")
        cls.textos = (config.BASE / "textos.md").read_text(encoding="utf-8")

    def test_tamanos(self):
        self.assertEqual(len(self.wide), 1828)
        self.assertEqual(len(self.long), 9126)
        self.assertEqual(len(self.wide[0]), 57)

    def test_datasets_conteos_dinamicos(self):
        self.assertIn("<strong>9.126</strong>", self.datasets)
        self.assertIn("<strong>1.828</strong>", self.datasets)
        self.assertNotIn("7.510", self.datasets)

    def test_cobertura_sobre_base(self):
        for needle in [
            "| 2022b | 434 | 263 | 127 | 48.3% |",
            "| 2023 | 229 | 224 | 98 | 43.8% |",
            "| 2024 | 610 | 476 | 383 | 80.5% |",
            "| 2025 | 501 | 418 | 296 | 70.8% |",
        ]:
            self.assertIn(needle, self.qa)
        self.assertIn("70.8%", self.datasets)
        self.assertIn("80.5%", self.datasets)

    def test_medianas_golden(self):
        for line in [
            "| 2022a | 45 | 5.12 | 2.15 | 11.01 |",
            "| 2022b | 127 | 8.37 | 2.08 | 43.75 |",
            "| 2023 | 98 | 5.90 | 1.04 | 46.09 |",
            "| 2024 | 383 | 8.00 | 3.17 | 25.00 |",
            "| 2025 | 296 | 9.37 | 3.76 | 24.20 |",
        ]:
            self.assertIn(line, self.qa)

    def test_muestra_2025(self):
        sample = [
            r for r in self.wide
            if r["ola"] == "2025" and r["situacion_laboral"] in ("trabaja", "trabajo_reciente")
        ]
        self.assertEqual(len(sample), 418)
        self.assertEqual(sum(1 for r in sample if r["situacion_laboral"] == "trabaja"), 373)
        self.assertEqual(sum(1 for r in sample if r["situacion_laboral"] == "trabajo_reciente"), 45)

    def test_textos_sin_n_hardcodeado(self):
        self.assertNotIn("n=418", self.textos)
        self.assertIn("n={n}", self.textos)
        self.assertIn("{n_trabaja}", self.textos)
        self.assertIn("{n_reciente}", self.textos)
        self.assertIn("{total_2025}", self.textos)

    def test_provenance_y_datapackage(self):
        provenance = json.loads((config.DATA_DIR / "provenance.json").read_text(encoding="utf-8"))
        names = {o["file"] for o in provenance["outputs"]}
        for name in ["encuesta_wigar_wide.csv", "schema.json", "tipo_cambio.csv", "tipo_cambio_diario.csv"]:
            self.assertIn(name, names)
        datapackage = json.loads((config.BASE / "datapackage.json").read_text(encoding="utf-8"))
        paths = {r["path"] for r in datapackage["resources"]}
        self.assertIn("data/tipo_cambio_diario.csv", paths)
        self.assertIn("docs/data/explorador.json", paths)

    def test_outputs_coinciden_con_provenance(self):
        provenance = json.loads((config.DATA_DIR / "provenance.json").read_text(encoding="utf-8"))
        self.assertTrue(provenance["outputs"])
        for item in provenance["outputs"]:
            with self.subTest(file=item["file"]):
                path = config.DATA_DIR / item["file"]
                self.assertTrue(path.exists(), item["file"])
                self.assertEqual(sha256(path), item["sha256"], item["file"])

    def test_sin_mep_en_dataset(self):
        self.assertFalse(any("mep" in c.lower() for c in self.wide[0]))

    def test_script_muestra_sin_mep(self):
        src = (config.BASE / "scripts" / "make_qa_sample.py").read_text(encoding="utf-8")
        self.assertNotIn("salary_usd_hour_mep", src)


class TestDocsSync(unittest.TestCase):
    def test_docs_data_igual_a_data(self):
        files = [
            "encuesta_wigar_wide.csv", "encuesta_wigar_multiselect.csv", "diccionario.csv",
            "tipo_cambio.csv", "tipo_cambio_diario.csv", "schema.json", "provenance.json",
            "instituciones_formacion_2025.csv",
        ]
        for name in files:
            with self.subTest(name=name):
                docs_path = config.DOCS_DIR / "data" / name
                self.assertTrue(docs_path.exists(), name)
                self.assertEqual(sha256(config.DATA_DIR / name), sha256(docs_path))

    def test_explorador_publicado(self):
        self.assertTrue((config.DOCS_DIR / "data" / "explorador.json").exists())


if __name__ == "__main__":
    unittest.main()

# -*- coding: utf-8 -*-
"""Tests de homologaciones."""
import unittest

from etl.mappings import (
    detect_areas,
    map_educacion,
    map_genero,
    map_provincia,
    map_seniority,
)


class TestAreas(unittest.TestCase):
    def test_multi_area(self):
        raw = (
            "Artes gráficas (2D, 3D, Diseño UI/UX, Animación, ilustración, modelación, MoGraph, etc)., "
            "Enseñanza (Capacitación, Docencia, Investigación, Formación, etc)"
        )
        self.assertEqual(detect_areas(raw), ["arte", "ensenanza"])

    def test_qa(self):
        self.assertEqual(detect_areas("QA (Testing, Data Analysis, etc)"), ["qa"])

    def test_game_design_no_desarrollo(self):
        self.assertEqual(
            detect_areas("Game Design (Diseño de videojuego, diseño de nivel, etc)"),
            ["game_design"],
        )

    def test_desarrollo(self):
        self.assertEqual(
            detect_areas("Desarrollo (Programación, DevOps, Backend, etc)"),
            ["desarrollo"],
        )


class TestGenero(unittest.TestCase):
    def test_2024(self):
        self.assertEqual(map_genero("2024", "Hombre cis"), "varon_cis")
        self.assertEqual(map_genero("2024", "Mujer cis"), "mujer_cis")
        self.assertEqual(map_genero("2024", "Persona no binaria/ G\u00e9nero Queer"), "no_binario")

    def test_2025(self):
        self.assertEqual(map_genero("2025", "Var\u00f3n"), "varon_cis")
        self.assertEqual(map_genero("2025", "Mujer"), "mujer_cis")
        self.assertEqual(map_genero("2025", "Var\u00f3n trans/masculinidad trans"), "varon_trans")

    def test_2022b_sin_decodificar(self):
        self.assertEqual(map_genero("2022b", "2"), "")


class TestEducacion(unittest.TestCase):
    def test_combinado(self):
        self.assertEqual(
            map_educacion("Terciario o Universitario incompleto"),
            ("terciario_universitario", "incompleto"),
        )

    def test_universitario(self):
        self.assertEqual(map_educacion("Universitario completo"), ("universitario", "completo"))


class TestProvincia(unittest.TestCase):
    def test_caba(self):
        self.assertEqual(map_provincia("Ciudad Aut\u00f3noma de Buenos Aires (CABA)"), "CABA")

    def test_buenos_aires(self):
        self.assertEqual(map_provincia("Provincia de Buenos Aires"), "Buenos Aires")


class TestSeniority(unittest.TestCase):
    def test_orden(self):
        self.assertEqual(map_seniority("2023", "Semi Senior"), "semi_senior")
        self.assertEqual(map_seniority("2023", "Senior"), "senior")
        self.assertEqual(map_seniority("2023", "Lead"), "lead")
        self.assertEqual(map_seniority("2023", "Direcci\u00f3n"), "direccion")


if __name__ == "__main__":
    unittest.main()

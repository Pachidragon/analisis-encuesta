# -*- coding: utf-8 -*-
"""Tests de parseo de salario."""
import unittest

from etl.salary import _parse_equipo_usd, parse_salary_text


class TestParseSalaryText(unittest.TestCase):
    def test_usd_explicito(self):
        p = parse_salary_text("USD 9 /h")
        self.assertEqual(p["amount"], 9)
        self.assertEqual(p["currency"], "USD")
        self.assertEqual(p["period"], "hour")

    def test_euro(self):
        p = parse_salary_text("20euros/hora")
        self.assertEqual(p["amount"], 20)
        self.assertEqual(p["currency"], "EUR")

    def test_ars_miles(self):
        p = parse_salary_text("$5.227,475")
        self.assertEqual(p["amount"], 5227.475)
        self.assertEqual(p["currency"], "ARS")

    def test_ars_millones(self):
        p = parse_salary_text("2.200.000")
        self.assertEqual(p["amount"], 2200000)

    def test_decimal_coma(self):
        p = parse_salary_text("6,25", currency_hint="USD")
        self.assertEqual(p["amount"], 6.25)
        self.assertEqual(p["currency"], "USD")

    def test_hint_ars(self):
        p = parse_salary_text("1500", currency_hint="ARS")
        self.assertEqual(p["amount"], 1500)
        self.assertEqual(p["currency"], "ARS")

    def test_multi_moneda(self):
        p = parse_salary_text("34 CAD = 26 USD aprox")
        self.assertEqual(p["amount"], 26)
        self.assertEqual(p["currency"], "USD")

    def test_vacio(self):
        p = parse_salary_text("No respondio")
        self.assertIsNone(p["amount"])

    def test_columna_equipo(self):
        self.assertEqual(_parse_equipo_usd("usd10,00"), 10)
        self.assertEqual(_parse_equipo_usd("usd9,37"), 9.37)
        self.assertIsNone(_parse_equipo_usd("#N/A"))
        self.assertIsNone(_parse_equipo_usd("#REF!"))


if __name__ == "__main__":
    unittest.main()

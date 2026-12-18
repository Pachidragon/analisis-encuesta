# -*- coding: utf-8 -*-
"""Tests de esquema y privacidad del dataset publicado."""
import csv
import unittest
from pathlib import Path

from etl import config

WIDE = config.DATA_DIR / "encuesta_wigar_wide.csv"
LONG = config.DATA_DIR / "encuesta_wigar_multiselect.csv"
DICT = config.DATA_DIR / "diccionario.csv"

FLAGS = {
    "ok", "missing", "no_salario", "unparseable", "outlier",
    "moneda_no_soportada", "crypto_sin_monto", "sin_fx",
}


def load(path: Path) -> list[dict]:
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


class TestSchema(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = load(WIDE)
        cls.header = list(cls.rows[0].keys()) if cls.rows else []
        cls.dict_rows = load(DICT)

    def test_columnas_coinciden(self):
        self.assertEqual(self.header, config.OUTPUT_COLUMNS)

    def test_diccionario_cubre_columnas(self):
        vars_ = {row["variable"] for row in self.dict_rows}
        self.assertEqual(set(self.header), vars_)

    def test_ids_unicos(self):
        ids = [row["resp_id"] for row in self.rows]
        self.assertEqual(len(ids), len(set(ids)))

    def test_olas(self):
        self.assertEqual({row["ola"] for row in self.rows}, set(config.WAVES))

    def test_campos_obligatorios(self):
        for row in self.rows:
            self.assertTrue(row["resp_id"])
            self.assertIn(row["ola"], config.WAVES)
            self.assertIn(row["calidad_ola"], {"alta", "media", "baja"})

    def test_flags_salario(self):
        for row in self.rows:
            self.assertIn(row["salary_flag"], FLAGS)

    def test_salario_limpio_en_rango(self):
        for row in self.rows:
            if row["salary_usd_hour_clean_oficial"]:
                value = float(row["salary_usd_hour_clean_oficial"])
                self.assertGreaterEqual(value, 0.5)
                self.assertLessEqual(value, 300)

    def test_2022b_sin_homologacion_dudosa(self):
        for row in self.rows:
            if row["ola"] == "2022b":
                self.assertEqual(row["genero_h"], "")
                self.assertEqual(row["provincia_h"], "")
                self.assertEqual(row["nivel_educativo_h"], "")
                self.assertEqual(row["seniority_h"], "")

    def test_genero_curado(self):
        permitidos = {
            "", "Mujer Cis", "Varon Cis", "No Binarie", "No binarie", "Género Fluido",
            "Mujer Trans", "Varon Trans", "Otro", "Mujer cis", "Varón cis",
            "Género fluido", "Varón trans", "Mujer trans", "Prefiero no decirlo",
            "Genero fluido",
            "Hombre cis", "Persona no binaria/ Género Queer", "Hombre trans",
            "Varón", "Mujer", "Persona no binaria", "Prefiero no contestar",
            "Otra identidad/ninguna de las anteriores",
            "Varón trans/masculinidad trans", "Mujer trans/travesti",
            "otro",
        }
        for row in self.rows:
            value = row["genero"]
            self.assertTrue(
                value in permitidos or value.startswith("codigo_"),
                f"género no curado: {value!r} en {row['resp_id']}",
            )

    def test_registro_2024(self):
        rows = [r for r in self.rows if r["ola"] == "2024"]
        no_reg = sum(1 for r in rows if r["situacion_registro_h"] == "no_registrado")
        reg = sum(1 for r in rows if r["situacion_registro_h"] == "registrado")
        self.assertGreater(no_reg, 0)
        self.assertLess(reg / len(rows), 0.55)

    def test_variables_nuevas_2025(self):
        rows = [r for r in self.rows if r["ola"] == "2025"]
        self.assertTrue(any(r["tipo_contrato_h"] for r in rows))
        self.assertTrue(any(r["game_jam_h"] for r in rows))
        self.assertTrue(any(r["juegos_publicados_h"] for r in rows))
        self.assertTrue(any(r["ingresos_publicacion_h"] for r in rows))
        self.assertTrue(any(r["liderazgo_h"] for r in rows))
        self.assertTrue(any(r["comunidad"] in ("true", "false") for r in rows))
        self.assertTrue(any(r["tipo_institucion_formacion_h"] for r in rows))

    def test_tipo_institucion_formacion(self):
        permitidos = {"", "publica", "privada", "mixta", "no_aplica"}
        for row in self.rows:
            self.assertIn(row["tipo_institucion_formacion_h"], permitidos)
            if row["ola"] != "2025":
                self.assertEqual(row["tipo_institucion_formacion_h"], "")

    def test_variables_condiciones_2025(self):
        permitidos = {
            "actividad_empresa_h": {"", "estudio_videojuegos", "software_servicios_informaticos",
                                    "educacion", "audiovisual", "marketing_publicidad", "otros",
                                    "esports", "medios_comunicacion", "localizacion"},
            "origen_empresa_h": {"", "nacional", "extranjero", "mixto", "publico"},
            "tipo_aporte_h": {"", "monotributo", "autonomo", "caja_provincial", "ninguna"},
            "aportes_jubilatorios_h": {"", "si", "no"},
            "horas_extras_h": {"", "si", "no"},
            "sentido_comunidad_h": {"", "apoyo", "colaboracion", "pertenencia", "redes",
                                    "aprendizaje", "critica", "ns_nc", "otro"},
        }
        for row in self.rows:
            for key, allowed in permitidos.items():
                self.assertIn(row[key], allowed, key)
                if row["ola"] != "2025":
                    self.assertEqual(row[key], "", key)
            if row["conformidad_contratacion_1_5"]:
                self.assertIn(row["conformidad_contratacion_1_5"], {"1", "2", "3", "4", "5"})

    def test_instituciones_formacion_2025(self):
        path = config.DATA_DIR / "instituciones_formacion_2025.csv"
        self.assertTrue(path.exists())
        rows = load(path)
        self.assertGreater(len(rows), 0)
        self.assertEqual(list(rows[0].keys()), ["institucion", "n"])
        self.assertNotIn("resp_id", rows[0])

    def test_estado_formacion_vj(self):
        permitidos = {"", "completa", "en_curso", "interrumpida", "no_aplica"}
        valores = set()
        for row in self.rows:
            self.assertIn(row["estado_formacion_vj_h"], permitidos)
            if row["ola"] in ("2023", "2025"):
                valores.add(row["estado_formacion_vj_h"])
            if row["ola"] in ("2022a", "2022b"):
                self.assertEqual(row["estado_formacion_vj_h"], "")
        self.assertTrue({"completa", "en_curso", "interrumpida", "no_aplica"} <= valores)

    def test_conteos_no_negativos(self):
        for row in self.rows:
            for key in ("violencia_count", "beneficios_count"):
                if row[key]:
                    self.assertGreaterEqual(int(row[key]), 0)


class TestPrivacidad(unittest.TestCase):
    def test_sin_columnas_prohibidas(self):
        with open(WIDE, encoding="utf-8", newline="") as f:
            header = next(csv.reader(f))
        for forbidden in config.FORBIDDEN_PUBLIC:
            self.assertNotIn(forbidden, header)

    def test_sin_texto_libre_largo(self):
        # Ninguna celda publicada debería superar los 500 caracteres.
        for row in load(WIDE):
            for key, value in row.items():
                self.assertLessEqual(len(value), 500, f"{key} demasiado largo en {row['resp_id']}")

    def test_sin_emails(self):
        for row in load(WIDE):
            for value in row.values():
                self.assertNotIn("@", value)

    def test_multiselect_solo_opciones(self):
        for row in load(LONG):
            self.assertIn(row["variable"], {"area", "violencia_motivo", "beneficio", "via_aprendizaje", "accion_genero"})
            self.assertTrue(row["opcion"])


if __name__ == "__main__":
    unittest.main()

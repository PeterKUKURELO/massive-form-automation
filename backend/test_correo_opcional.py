import unittest
from unittest.mock import patch

import pandas as pd

from excel_reader import leer_excel
from utils import resolver_correo


class CorreoOpcionalTests(unittest.TestCase):
    def test_usa_el_correo_recibido(self):
        self.assertEqual(
            resolver_correo("987654321", " persona@gmail.com "),
            "persona@gmail.com",
        )

    def test_genera_correo_si_la_celda_esta_vacia(self):
        self.assertEqual(
            resolver_correo("987654321", ""),
            "987654321@nogmail.com",
        )

    def test_excel_conserva_correo_y_permite_celda_vacia(self):
        filas = pd.DataFrame([
            {
                "Nombre": "Camila",
                "Apellido": "Rojas",
                "Número Celular": "987654321",
                "Zona": "LIMA",
                "Es Primer Hijo": "SI",
                "Fecha de Nacimiento": pd.Timestamp("2024-01-15"),
                "Correo": "camila@gmail.com",
            },
            {
                "Nombre": "Mateo",
                "Apellido": "Quispe",
                "Número Celular": "912345678",
                "Zona": "CUSCO",
                "Es Primer Hijo": "NO",
                "Fecha de Nacimiento": pd.Timestamp("2024-02-10"),
                "Correo": None,
            },
        ])

        with patch("excel_reader.pd.read_excel", return_value=filas):
            registros = leer_excel("prueba.xlsx")

        self.assertEqual(registros[0]["Correo"], "camila@gmail.com")
        self.assertEqual(registros[1]["Correo"], "")


if __name__ == "__main__":
    unittest.main()

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from comparar_leituras import comparar, classificar


class TestComparar(unittest.TestCase):
    def test_divergencia_de_numero(self):
        div, att = comparar("baptizei a Maria em vinte e nove de Março", "baptizei a Maria em trinta e nove de Março")
        self.assertEqual(len(div), 1)
        self.assertIn("vinte", div[0][1])

    def test_concordam_mas_nomes_ficam_para_rever(self):
        div, att = comparar("filha de Manoel Gomes", "filha de Manoel Gomes")
        self.assertEqual(div, [])
        palavras = [p for p, _ in att]
        self.assertIn("Manoel", palavras)
        self.assertIn("Gomes", palavras)

    def test_classificar(self):
        self.assertIn("número", classificar("1742"))
        self.assertIn("nome", classificar("Joze"))
        self.assertIn("abreviatura", classificar("Fr.a"))


if __name__ == "__main__":
    unittest.main()

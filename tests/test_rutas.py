import copy
import unittest
from math import inf
from data.red_ejemplo import RED
from src.grafo import construir_grafo
from src.rutas import mejor_ruta

class PruebasRutas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = copy.deepcopy(RED)

    def ruta(self, inicio, fin, base=None):
        return mejor_ruta(construir_grafo(base or self.base), inicio, fin)

    def test_01_camino_optimo(self):
        self.assertEqual(self.ruta("A", "D"), (["A", "C", "B", "D"], 8.0))

    def test_02_tramo_directo(self):
        self.assertEqual(self.ruta("B", "D"), (["B", "D"], 5.0))

    def test_03_origen_igual_destino(self):
        self.assertEqual(self.ruta("A", "A"), (["A"], 0.0))

    def test_04_sin_camino(self):
        camino, costo = self.ruta("E", "D")
        self.assertIsNone(camino)
        self.assertEqual(costo, inf)

    def test_05_origen_invalido(self):
        with self.assertRaises(ValueError):
            self.ruta("X", "D")

    def test_06_destino_invalido(self):
        with self.assertRaises(ValueError):
            self.ruta("A", "X")

    def test_07_estacion_cerrada(self):
        base = copy.deepcopy(self.base)
        base["estaciones_cerradas"] = ["C"]
        self.assertEqual(self.ruta("A", "D", base), (["A", "B", "D"], 9.0))

    def test_08_conexion_inactiva(self):
        base = copy.deepcopy(self.base)
        base["conexiones"][2]["activa"] = False
        self.assertEqual(self.ruta("A", "D", base), (["A", "B", "D"], 9.0))

    def test_09_sentido_inverso(self):
        self.assertEqual(self.ruta("D", "A"), (["D", "B", "C", "A"], 8.0))

    def test_10_tiempo_negativo(self):
        base = copy.deepcopy(self.base)
        base["conexiones"][0]["minutos"] = -4
        with self.assertRaises(ValueError):
            construir_grafo(base)

    def test_11_cierre_no_existente(self):
        base = copy.deepcopy(self.base)
        base["estaciones_cerradas"] = ["X"]
        with self.assertRaises(ValueError):
            construir_grafo(base)


if __name__ == "__main__":
    unittest.main()

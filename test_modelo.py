import unittest
import pandas as pd
from agrupar import BASE, analizar, preparar
from generar import generar


class Pruebas(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(BASE/'datos/escenarios_10.csv')
        cls.tabla = preparar(cls.df)
        cls.res = analizar(cls.tabla)

    def test_simulacion(self):
        pd.testing.assert_frame_equal(generar(), self.df)

    def test_cobertura(self):
        self.assertEqual(len(self.tabla),1250)
        self.assertEqual(len(preparar(pd.read_csv(BASE/'datos/original_4.csv'),4)),1250)

    def test_repetido(self):
        with self.assertRaisesRegex(ValueError,'repetidos'):
            preparar(pd.concat([self.df,self.df.iloc[:1]]))

    def test_faltante(self):
        with self.assertRaisesRegex(ValueError,'incompletos'):
            preparar(self.df.iloc[1:])

    def test_dominio(self):
        with self.assertRaisesRegex(ValueError,'dominio'):
            preparar(self.df.assign(ocupacion_pct=101))

    def test_agregacion(self):
        fila = self.tabla.loc['E0001']
        self.assertAlmostEqual(fila.trafico,1.4)
        self.assertAlmostEqual(fila.ocupacion_pct,75.04)
        self.assertAlmostEqual(fila.exceso_pct,59.6375)

    def test_seleccion(self):
        c = self.res['comparacion']
        self.assertEqual(c.k.tolist(),list(range(2,7)))
        self.assertTrue(c.silueta.between(-1,1).all())
        self.assertEqual(c.loc[c.silueta.idxmax(),'k'],len(self.res['perfiles']))
        self.assertEqual(self.res['perfiles'].escenarios.sum(),1250)

    def test_exclusion(self):
        alterna = self.tabla.assign(pico=False, exceso_pct=0, hora=12, clima='seco')
        pd.testing.assert_series_equal(analizar(alterna)['asignaciones'].grupo,
                                       self.res['asignaciones'].grupo)

    def test_estabilidad(self):
        self.assertTrue(self.res['estabilidad'].ari.ge(.95).all())

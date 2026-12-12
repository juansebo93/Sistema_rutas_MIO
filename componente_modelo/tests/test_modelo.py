import unittest
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.metrics import (
    mean_absolute_error,
    root_mean_squared_error,
    r2_score
)

# Ubicación de los archivos del proyecto
ruta_proyecto = Path(__file__).resolve().parents[2]

ruta_datos = (
    ruta_proyecto / "componente_datos" / "data"
    / "dataset_transporte.csv"
)

ruta_resultados = (
    ruta_proyecto / "componente_modelo" / "resultados"
)


class TestModelo(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Cargar los archivos una sola vez
        cls.datos = pd.read_csv(ruta_datos)

        cls.predicciones = pd.read_csv(
            ruta_resultados / "predicciones.csv"
        )

        cls.train = pd.read_csv(
            ruta_resultados / "escenarios_train.csv"
        )

        cls.test = pd.read_csv(
            ruta_resultados / "escenarios_test.csv"
        )

        # Recuperar los tiempos para comparar los modelos
        cls.simulado = cls.predicciones["tiempo_simulado"]
        cls.base = cls.predicciones["tiempo_base"]
        cls.predicho = cls.predicciones["tiempo_predicho"]

    # P01: verificar la integridad del dataset
    def test_01_integridad_dataset(self):

        self.assertEqual(self.datos.shape, (12500, 11))

        self.assertEqual(
            self.datos["id_escenario"].nunique(),
            1250
        )

        self.assertEqual(
            self.datos["tramo"].nunique(),
            10
        )

        # Verificar que no se repitan tramos por escenario
        duplicados = self.datos.duplicated(
            subset=["id_escenario", "tramo"]
        ).sum()

        self.assertEqual(duplicados, 0)

    # P02: comprobar que no existan valores faltantes
    def test_02_valores_faltantes(self):

        self.assertEqual(
            self.datos.isnull().sum().sum(),
            0
        )

        self.assertEqual(
            self.predicciones.isnull().sum().sum(),
            0
        )

        self.assertEqual(
            self.train.isnull().sum().sum(),
            0
        )

        self.assertEqual(
            self.test.isnull().sum().sum(),
            0
        )

    # P03: verificar la división del 80/20
    def test_03_division_datos(self):

        self.assertEqual(len(self.train), 1000)
        self.assertEqual(len(self.test), 250)

        self.assertEqual(
            self.train["id_escenario"].nunique(),
            1000
        )

        self.assertEqual(
            self.test["id_escenario"].nunique(),
            250
        )

        # Comprobar la cantidad de registros de cada conjunto
        registros_train = self.datos[
            self.datos["id_escenario"].isin(
                self.train["id_escenario"]
            )
        ]

        registros_test = self.datos[
            self.datos["id_escenario"].isin(
                self.test["id_escenario"]
            )
        ]

        self.assertEqual(len(registros_train), 10000)
        self.assertEqual(len(registros_test), 2500)

    # P04: verificar que no existan escenarios compartidos
    def test_04_fuga_informacion(self):

        grupos_train = set(self.train["id_escenario"])
        grupos_test = set(self.test["id_escenario"])

        compartidos = grupos_train.intersection(grupos_test)

        self.assertEqual(len(compartidos), 0)

        # Verificar que se utilizaron todos los escenarios
        self.assertEqual(
            grupos_train.union(grupos_test),
            set(self.datos["id_escenario"])
        )

        # Las predicciones deben pertenecer al conjunto de prueba
        self.assertEqual(
            set(self.predicciones["id_escenario"]),
            grupos_test
        )

    # P05: verificar la cantidad de predicciones
    def test_05_cantidad_predicciones(self):

        self.assertEqual(len(self.predicciones), 2500)

        self.assertEqual(
            self.predicciones["id_escenario"].nunique(),
            250
        )

        # Cada escenario debe tener diez recorridos
        recorridos = self.predicciones.groupby(
            "id_escenario"
        ).size()

        self.assertTrue((recorridos == 10).all())

        # Verificar que no existan predicciones duplicadas
        duplicados = self.predicciones.duplicated(
            subset=["id_escenario", "tramo"]
        ).sum()

        self.assertEqual(duplicados, 0)

    # P06: comprobar que las predicciones sean válidas
    def test_06_predicciones_validas(self):

        self.assertTrue(
            (self.predicho > 0).all()
        )

        self.assertTrue(
            np.isfinite(self.predicho).all()
        )

    # P07: comparar el error absoluto medio
    def test_07_mejora_mae(self):

        mae_base = mean_absolute_error(
            self.simulado,
            self.base
        )

        mae_modelo = mean_absolute_error(
            self.simulado,
            self.predicho
        )

        self.assertLess(mae_modelo, mae_base)

    # P08: comparar la raíz del error cuadrático medio
    def test_08_mejora_rmse(self):

        rmse_base = root_mean_squared_error(
            self.simulado,
            self.base
        )

        rmse_modelo = root_mean_squared_error(
            self.simulado,
            self.predicho
        )

        self.assertLess(rmse_modelo, rmse_base)

    # P09: comparar el coeficiente de determinación
    def test_09_mejora_r2(self):

        r2_base = r2_score(
            self.simulado,
            self.base
        )

        r2_modelo = r2_score(
            self.simulado,
            self.predicho
        )

        self.assertGreater(r2_modelo, r2_base)

    # P10: verificar el cálculo de los errores
    def test_10_calculo_errores(self):

        error_calculado = self.simulado - self.predicho

        error_absoluto_calculado = abs(error_calculado)

        # Comparar los errores calculados con los guardados
        np.testing.assert_allclose(
            error_calculado,
            self.predicciones["error"],
            rtol=1e-7,
            atol=1e-9
        )

        np.testing.assert_allclose(
            error_absoluto_calculado,
            self.predicciones["error_absoluto"],
            rtol=1e-7,
            atol=1e-9
        )


# Ejecutar las pruebas
if __name__ == "__main__":
    unittest.main(verbosity=2)



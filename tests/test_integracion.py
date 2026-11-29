
import subprocess
import sys
import unittest
from pathlib import Path

# Carpeta principal del proyecto
ROOT = Path(__file__).resolve().parents[1]


def ejecutar_programa(*argumentos):
    """Ejecuta el programa como lo haría el usuario."""
    return subprocess.run(
        [sys.executable, "-m", "src.main", *argumentos],
        cwd=ROOT,
        capture_output=True,
        text=True
    )


class PruebasIntegracion(unittest.TestCase):

    def test_ruta_normal(self):
        resultado = ejecutar_programa("A", "D")
        salida = resultado.stdout + resultado.stderr

        self.assertEqual(resultado.returncode, 0, salida)
        self.assertRegex(salida, r"8\s+minutos?")

    def test_estacion_c_cerrada(self):
        resultado = ejecutar_programa(
            "A", "D", "--cerrar", "C"
        )
        salida = resultado.stdout + resultado.stderr

        self.assertEqual(resultado.returncode, 0, salida)
        self.assertRegex(salida, r"9\s+minutos?")


if __name__ == "__main__":
    unittest.main()

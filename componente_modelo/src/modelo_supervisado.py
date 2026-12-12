import pandas as pd
from pathlib import Path

# Ubicación de la carpeta principal del proyecto
ruta_proyecto = Path(__file__).resolve().parents[2]

# Ubicación del dataset generado por Juan Pablo
ruta_datos = ruta_proyecto / "componente_datos" / "data" / "dataset_transporte.csv"

# Cargar los datos
datos = pd.read_csv(ruta_datos)

# Revisar la información general
print("Dimensiones del dataset:", datos.shape)
print("\nPrimeros cinco registros:")
print(datos.head())

print("\nInformación de las variables:")
datos.info()

print("\nValores faltantes:")
print(datos.isnull().sum())

print("\nNúmero de escenarios:", datos["id_escenario"].nunique())

# Variables que utilizaremos para hacer la predicción
variables = [
    "tiempo_base_min",
    "dia_semana",
    "hora",
    "trafico",
    "ocupacion_pct",
    "clima"
]

X = datos[variables]

# Variable que queremos predecir
y = datos["tiempo_recorrido_min"]

# Identificador para separar los escenarios
grupos = datos["id_escenario"]

print("\nDimensiones de X:", X.shape)
print("Dimensiones de y:", y.shape)
print("Cantidad de grupos:", grupos.nunique())
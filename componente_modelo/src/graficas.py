import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Ubicación de los resultados
ruta_modelo = Path(__file__).resolve().parents[1]
ruta_resultados = ruta_modelo / "resultados"

# Cargar las predicciones
datos = pd.read_csv(ruta_resultados / "predicciones.csv")

# Configurar el estilo de las gráficas
sns.set_theme(style="whitegrid")

# Verificar los datos
print("Predicciones cargadas:", len(datos))
print(datos.head())

# Gráfica 1: tiempos simulados frente a predichos
plt.figure(figsize=(9, 6))

sns.scatterplot(
    data=datos,
    x="tiempo_simulado",
    y="tiempo_predicho",
    alpha=0.4,
    color="steelblue",
    s=25,
    edgecolor=None
)

# Línea de predicción perfecta
limite = max(
    datos["tiempo_simulado"].max(),
    datos["tiempo_predicho"].max()
) + 1

plt.plot(
    [0, limite],
    [0, limite],
    color="red",
    linestyle="--",
    label="Predicción perfecta"
)

plt.title("Comparación entre tiempos simulados y predichos")
plt.xlabel("Tiempo simulado (minutos)")
plt.ylabel("Tiempo predicho (minutos)")
plt.xlim(0, limite)
plt.ylim(0, limite)
plt.legend()
plt.tight_layout()

# Guardar la gráfica
plt.savefig(
    ruta_resultados / "01_simulados_vs_predichos.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

from sklearn.metrics import mean_absolute_error, root_mean_squared_error

# Gráfica 2: comparación de errores entre modelos
simulado = datos["tiempo_simulado"]
base = datos["tiempo_base"]
predicho = datos["tiempo_predicho"]

# Calcular las métricas directamente desde el CSV
comparacion = pd.DataFrame({
    "Métrica": ["MAE", "RMSE"],
    "Modelo base": [
        mean_absolute_error(simulado, base),
        root_mean_squared_error(simulado, base)
    ],
    "Árbol optimizado": [
        mean_absolute_error(simulado, predicho),
        root_mean_squared_error(simulado, predicho)
    ]
})

# Crear gráfica de barras
ax = comparacion.plot(
    x="Métrica",
    kind="bar",
    figsize=(9, 6),
    color=["#E76F51", "#457B9D"],
    rot=0,
    width=0.7
)

# Mostrar los valores encima de cada barra
for barras in ax.containers:
    ax.bar_label(barras, fmt="%.4f", padding=4)

plt.title("Comparación de errores entre modelos")
plt.ylabel("Error (minutos)")
plt.xlabel("Métrica de evaluación")
plt.ylim(0, 2.8)
plt.legend()
plt.tight_layout()

# Guardar la gráfica
plt.savefig(
    ruta_resultados / "02_comparacion_metricas.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Gráfica 3: distribución de los errores
plt.figure(figsize=(9, 6))

sns.histplot(
    data=datos,
    x="error",
    bins=50,
    kde=True,
    color="steelblue",
    edgecolor="white"
)

# Línea de referencia para el error cero
plt.axvline(
    x=0,
    color="red",
    linestyle="--",
    label="Error cero"
)

plt.title("Distribución de los errores de predicción")
plt.xlabel("Error de predicción (minutos)")
plt.ylabel("Frecuencia")
plt.legend()
plt.tight_layout()

plt.savefig(
    ruta_resultados / "03_distribucion_errores.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# Estadísticas de los errores
print("\nANÁLISIS DE ERRORES")
print("Media:", round(datos["error"].mean(), 4))
print("Mediana:", round(datos["error"].median(), 4))
print("Desviación estándar:", round(datos["error"].std(), 4))
print("Error mínimo:", round(datos["error"].min(), 4))
print("Error máximo:", round(datos["error"].max(), 4))


# Gráfica 4: importancia de las variables
importancias = pd.read_csv(
    ruta_resultados / "importancia_variables.csv"
)

# Agrupar las categorías de las variables originales
def identificar_variable(nombre):
    if "tiempo_base" in nombre:
        return "Tiempo base"
    elif "trafico" in nombre:
        return "Tráfico"
    elif "ocupacion" in nombre:
        return "Ocupación"
    elif "clima" in nombre:
        return "Clima"
    elif "hora" in nombre:
        return "Hora"
    elif "dia_semana" in nombre:
        return "Día de la semana"
    return nombre


importancias["nombre"] = importancias["variable"].apply(
    identificar_variable
)

# Sumar las importancias y convertirlas en porcentajes
resumen = importancias.groupby("nombre")["importancia"].sum()
resumen = (resumen * 100).sort_values()

# Crear gráfica de barras horizontales
fig, ax = plt.subplots(figsize=(10, 6))

barras = ax.barh(
    resumen.index,
    resumen.values,
    color="steelblue"
)

# Mostrar los porcentajes
ax.bar_label(barras, fmt="%.4f%%", padding=5)

ax.set_title("Importancia de las variables predictoras")
ax.set_xlabel("Importancia relativa (%)")
ax.set_xlim(0, 110)

plt.tight_layout()

plt.savefig(
    ruta_resultados / "04_importancia_variables.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


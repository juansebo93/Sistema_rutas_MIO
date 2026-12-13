"""Análisis exploratorio de la muestra sintética (no incluye entrenamiento)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import FuncFormatter
from generar_dataset import ROOT

ORDEN = ["A-B", "A-C", "C-B", "B-D"]
COMA = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ","))


def cargar():
    df = pd.read_csv(ROOT / "data/dataset_transporte.csv")
    df["relativo"] = df.tiempo_recorrido_min / df.tiempo_base_min
    return df


def graficar(df, carpeta):
    carpeta.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
    ax.hist(df.tiempo_recorrido_min, bins=40, color="#4f8cc9", edgecolor="white")
    ax.set_xlabel("Tiempo de recorrido (min)")
    ax.set_ylabel("Frecuencia")
    ax.set_title("Distribución del tiempo simulado")
    ax.xaxis.set_major_formatter(COMA)
    fig.tight_layout()
    fig.savefig(carpeta / "01_distribucion.png")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
    ax.boxplot([df[df.tramo == t].tiempo_recorrido_min for t in ORDEN])
    ax.set_xticks(range(1, len(ORDEN) + 1))
    ax.set_xticklabels([t.replace("-", " → ") for t in ORDEN])
    ax.set_xlabel("Tramo dirigido")
    ax.set_ylabel("Tiempo de recorrido (min)")
    ax.set_title("Tiempo simulado por tramo")
    ax.yaxis.set_major_formatter(COMA)
    fig.tight_layout()
    fig.savefig(carpeta / "02_tramos.png")
    plt.close(fig)

    medias = df.groupby("trafico").relativo.mean()
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
    barras = ax.bar(["Bajo (0)", "Medio (1)", "Alto (2)"], medias.values, color="#1f4e79", width=0.6)
    for b, v in zip(barras, medias.values):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.03, f"{v:.3f}".replace(".", ","), ha="center")
    ax.set_xlabel("Nivel de tráfico")
    ax.set_ylabel("Tiempo simulado / tiempo base")
    ax.set_title("Tiempo relativo al tiempo base por nivel de tráfico")
    ax.set_ylim(0, 1.9)
    ax.yaxis.set_major_formatter(COMA)
    fig.tight_layout()
    fig.savefig(carpeta / "03_trafico.png")
    plt.close(fig)


def resumen(df):
    lineas = [
        f"Filas: {len(df)} | Escenarios: {df.id_escenario.nunique()}",
        f"Nulos: {int(df.isna().sum().sum())} | Duplicados: {int(df.duplicated().sum())}",
        "",
        "Tiempo de recorrido por tramo (min):",
        df.groupby("tramo").tiempo_recorrido_min.describe().loc[ORDEN].round(3).to_string(),
        "",
        "Tiempo relativo promedio por nivel de tráfico:",
        df.groupby("trafico").relativo.mean().round(3).to_string(),
        "",
        "Tiempo relativo promedio por clima:",
        df.groupby("clima").relativo.mean().round(3).to_string(),
    ]
    return "\n".join(lineas)


if __name__ == "__main__":
    datos = cargar()
    carpeta = ROOT / "resultados"
    graficar(datos, carpeta)
    texto = resumen(datos)
    (carpeta / "resumen_exploratorio.txt").write_text(texto + "\n", encoding="utf-8")
    print(texto)
    print("\nGráficas guardadas en resultados/: 01_distribucion.png, 02_tramos.png, 03_trafico.png")

"""Simulador académico: no usa mediciones reales del MIO."""
# Adaptación del generador de Juan Pablo Guerrero Patiño (actividad 5).
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
SEMILLA = 42
N_ESCENARIOS = 1250
DIAS = ['lunes', 'martes', 'miercoles', 'jueves', 'viernes', 'sabado', 'domingo']

def generar(n=N_ESCENARIOS, semilla=SEMILLA):
    rng = np.random.default_rng(semilla)
    aristas = [("A","B",4),("A","C",2),("C","B",1),("B","D",5),("C","D",10)]
    red = aristas + [(b,a,t) for a,b,t in aristas]
    filas = []
    for i in range(n):
        dia = rng.choice(DIAS)
        hora = int(rng.integers(5, 23))
        pico = dia in DIAS[:5] and (6 <= hora <= 8 or 16 <= hora <= 19)
        clima = rng.choice(['seco', 'lluvia'], p=[.75, .25])
        # Condiciones disponibles antes de predecir; supuestos, no datos calibrados.
        for origen, destino, base in red:
            trafico = int(rng.choice([0, 1, 2], p=[.15,.40,.45] if pico else [.55,.35,.10]))
            ocupacion = round(float(np.clip(rng.normal(73 if pico else 42, 15), 0, 100)), 1)
            ruido = rng.normal(0, .12*base)
            tiempo = max(.25, base*(1+.20*trafico+.003*ocupacion+.12*(clima=='lluvia')+.08*pico)+ruido)
            filas.append(dict(id_escenario=f'E{i+1:04d}', tramo=origen+'-'+destino,
                origen=origen, destino=destino, tiempo_base_min=base,
                dia_semana=dia, hora=hora, trafico=trafico, ocupacion_pct=ocupacion, clima=clima,
                tiempo_recorrido_min=round(float(tiempo), 3)))
    return pd.DataFrame(filas)

if __name__ == '__main__':
    df = generar()
    df.to_csv(ROOT/'datos/escenarios_10.csv', index=False)
    print(f'{len(df)} filas; {df.id_escenario.nunique()} escenarios; semilla {SEMILLA}.')

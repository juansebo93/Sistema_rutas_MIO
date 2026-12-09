# Transporte masivo inteligente: componente de datos

Actividad de aprendizaje supervisado de la asignatura Inteligencia Artificial (Corporación Universitaria Iberoamericana). Este componente prepara los datos con los que se entrena el árbol de regresión que estima el tiempo de recorrido de cada tramo de la red construida en la Actividad 2 (https://github.com/juansebo93/Sistema_rutas_MIO).

La red es didáctica y los datos son sintéticos: no representan la operación real del MIO de Cali.

## Contenido

| Ruta | Descripción |
| --- | --- |
| `data/red_transporte.json` | Cuatro tramos dirigidos de la Actividad 2 (A→B 4 min, A→C 2 min, C→B 1 min, B→D 5 min) |
| `data/dataset_transporte.csv` | 5.000 registros: 1.250 escenarios de cuatro tramos, semilla 42 |
| `src/generar_dataset.py` | Generación reproducible de la muestra |
| `src/validar_dataset.py` | 16 controles de calidad; guarda el resultado en `resultados/validacion.txt` |
| `src/analisis_exploratorio.py` y `analisis_exploratorio.ipynb` | Estadísticas descriptivas y gráficas |
| `docs/descripcion_datos.pdf` | Fuentes, metodología, diccionario de datos, validación y análisis exploratorio (APA 7) |
| `docs/mapa_conceptual.pdf` | Aprendizaje supervisado, árboles de decisión y su aplicación al proyecto |

## Cómo ejecutar

Desde esta carpeta, con Python 3.10 o posterior:

```bash
python -m pip install -r requirements.txt
python src/generar_dataset.py
python src/validar_dataset.py
python src/analisis_exploratorio.py
```

## Uso de los datos en el modelo

- Variable objetivo: `tiempo_recorrido_min` (minutos). No usarla como entrada ni calcular variables a partir de ella.
- Entradas sugeridas: `tiempo_base_min`, `dia_semana`, `hora`, `trafico`, `ocupacion_pct`, `clima`. `tramo` es opcional; `origen` y `destino` son redundantes; `id_escenario` no es un predictor.
- Separar entrenamiento (80 %) y prueba (20 %) por grupos de `id_escenario` con `GroupShuffleSplit(random_state=42)`, no por filas.
- Ajustar la codificación (`OneHotEncoder(handle_unknown="ignore")` dentro de un `Pipeline`) y los hiperparámetros solo con el entrenamiento, por ejemplo con `GroupKFold`.
- Reportar MAE, RMSE y R², y compararlos con usar `tiempo_base_min` como predicción en el mismo conjunto de prueba.
- Si las predicciones se usan como pesos en Dijkstra, los cierres de estaciones se siguen manejando con las reglas de disponibilidad y no como tiempos iguales a cero.

## Limitaciones

Las distribuciones y los coeficientes del simulador son supuestos pedagógicos que no se calibraron con datos reales, y la red no tiene distancias, ubicaciones ni fechas reales. El modelo entrenado con esta muestra puede aprender los patrones del simulador, pero no demuestra precisión sobre viajes reales del MIO.

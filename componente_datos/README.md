# Transporte masivo inteligente | Componente de datos

**Actividad de aprendizaje supervisado — Persona 1: Juan Pablo Guerrero Patiño.**

Extensión académica de la Actividad 2 del equipo Guerrero Patiño y Borraez Vivas. La red es didáctica; no representa la operación del MIO. Se verificó data/red_ejemplo.py en la terminal del equipo: cinco conexiones bidireccionales, diez aristas dirigidas y E aislada. El repositorio consultado es https://github.com/juansebo93/Sistema_rutas_MIO. No se modificó el repositorio remoto.

## Reproducción

Desde esta carpeta, Python 3.10 o posterior:

```bash
python -m pip install -r requirements.txt
python src/generar_dataset.py
python src/validar_dataset.py
python src/analisis_exploratorio.py
```

`data/dataset_transporte.csv`: 12.500 filas, 1.250 escenarios independientes de diez tramos. Semilla 42. `resultados/validacion.txt`: controles ejecutados. `docs/`: documentación, mapa, fuentes y guion. `analisis_exploratorio.ipynb`: cuaderno opcional con resultados.

## Contrato para Persona 2

- Objetivo `y`: `tiempo_recorrido_min` (minutos). Nunca usarlo en X ni usar variables derivadas de él como entrada.
- X recomendado: `tiempo_base_min`, `dia_semana`, `hora`, `trafico`, `ocupacion_pct`, `clima`. Opcional: `tramo` (redundante con tiempo base en esta red). `origen`, `destino` son metadatos redundantes. No usar `id_escenario` como predictor.
- Separar 80/20 por grupos de `id_escenario` (GroupShuffleSplit, random_state=42), no por filas. Ajustar codificación y modelo solo con entrenamiento; usar GroupKFold para selección de hiperparámetros dentro del entrenamiento. Codificar categorías con OneHotEncoder(handle_unknown='ignore') dentro de Pipeline/ColumnTransformer. No usar el conjunto de prueba para ajustar hiperparámetros. Reportar MAE, RMSE, R² y comparar con `tiempo_base_min` como línea base en exactamente el mismo conjunto de prueba.
- El tiempo de cada tramo es positivo; los cierres se conservan como reglas externas, no como tiempo cero. Si se integra Dijkstra, usar predicciones positivas por tramo y excluir aristas no disponibles. No sumar tiempos de rutas no existentes. Para rutas nuevas o reales no existe evidencia de generalización.
- No se incluye entrenamiento, métricas predictivas ni pruebas del modelo: son responsabilidad de Persona 2. Los 16 controles son únicamente de calidad de datos.

## Integración Git (sin sobrescribir Actividad 2)

1. Abrir/clonar el repositorio del equipo, actualizar la rama de trabajo. La rama propia ya fue creada en la terminal.
2. Copiar la carpeta `componente_datos` dentro del repositorio; ejecutar los tres comandos anteriores desde dicha carpeta y revisar archivos. La topología completa se verificó en el archivo Python original.
3. Desde la raíz del repositorio, después de copiar:

```bash
git switch actividad-supervisada-datos
git add componente_datos/data/red_transporte.json componente_datos/src/generar_dataset.py componente_datos/data/dataset_transporte.csv componente_datos/requirements.txt
git commit -m "feat: generar muestra sintetica por tramo"
git add componente_datos/src/validar_dataset.py componente_datos/src/analisis_exploratorio.py componente_datos/resultados componente_datos/analisis_exploratorio.ipynb
git commit -m "test: validar y explorar datos de transporte"
git add componente_datos/docs componente_datos/README.md
git commit -m "docs: describir datos, fuentes y fundamentos"
git push -u origin actividad-supervisada-datos
```

Crear la rama solo una vez (si ya existe, `git switch actividad-supervisada-datos`). Estos son ejemplos de commits a realizar tras revisar y comprender el trabajo, no commits ya realizados. Coordinar integración mediante pull request, invitar al tutor, grabar el video entre ambos y publicar el PDF final con enlaces. Usar los nombres y cuentas reales de quienes efectivamente revisen y desarrollen los aportes; respetar la política académica sobre herramientas de IA.

## Limitaciones

Distribuciones y coeficientes elegidos con fines pedagógicos. No hay distancias verificadas, registros GPS, demanda medida ni fechas reales. No se afirma haber leído el texto completo del capítulo 17; se verificó su referencia bibliográfica y se usó documentación complementaria de árboles. Los patrones del EDA son consecuencia del simulador, no evidencia causal empírica.

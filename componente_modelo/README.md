# Transporte masivo inteligente: modelo de aprendizaje supervisado

Este componente forma parte del proyecto de Inteligencia Artificial
de la Corporación Universitaria Iberoamericana, basado en una red
didáctica inspirada en el sistema de transporte MIO de Cali.

En las actividades anteriores se utilizó el algoritmo de Dijkstra
para encontrar las rutas de menor tiempo entre estaciones, trabajando
con tiempos de recorrido fijos. Sin embargo, las condiciones de un
viaje pueden cambiar dependiendo del tráfico, la hora, la ocupación
del vehículo y el clima.

Por esta razón, desarrollamos un árbol de regresión que permite
estimar el tiempo de recorrido de cada tramo considerando estas
variables.

## 1. Objetivo

Desarrollar y evaluar un modelo de aprendizaje supervisado que
permita estimar los tiempos de recorrido entre estaciones y comparar
su rendimiento con los tiempos fijos utilizados en el proyecto
original.

## 2. Datos utilizados

Para el entrenamiento se utilizó el dataset preparado en el
componente de datos del proyecto, disponible en:

[dataset_transporte.csv](../componente_datos/data/dataset_transporte.csv)

El conjunto de datos contiene:

- 12.500 registros.
- 1.250 escenarios.
- 10 tramos dirigidos.
- 11 variables.
- 5 conexiones bidireccionales.

Los datos fueron generados mediante una simulación con fines
académicos y no corresponden a mediciones reales del MIO.

### Variables del modelo

| Variable | Descripción |
|---|---|
| tiempo_base_min | Tiempo original del tramo en minutos |
| dia_semana | Día en que se realiza el recorrido |
| hora | Hora de salida |
| trafico | Nivel de tráfico: bajo, medio o alto |
| ocupacion_pct | Porcentaje de ocupación del vehículo |
| clima | Condición meteorológica |

La variable objetivo es `tiempo_recorrido_min`, que representa
el tiempo simulado de desplazamiento entre dos estaciones.

El identificador `id_escenario` se utilizó para separar los datos
de entrenamiento y prueba.

## 3. Estructura del componente

```text
componente_modelo/
├── src/
│   ├── modelo_supervisado.py
│   └── graficas.py
├── tests/
│   └── test_modelo.py
├── resultados/
│   ├── predicciones.csv
│   ├── importancia_variables.csv
│   ├── escenarios_train.csv
│   ├── escenarios_test.csv
│   ├── pruebas_modelo.txt
│   ├── 01_simulados_vs_predichos.png
│   ├── 02_comparacion_metricas.png
│   ├── 03_distribucion_errores.png
│   ├── 04_importancia_variables.png
│   └── 05_arbol_regresion.png
├── docs/
├── requirements.txt
└── README.md
```

## 4. Instalación

El proyecto se desarrolló utilizando Python 3.13 en Windows.

Las principales librerías utilizadas fueron:

- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Unittest (incluida en Python)

Los siguientes comandos se deben ejecutar desde la carpeta
principal del repositorio.

### Crear un entorno virtual

```powershell
python -m venv .venv
```

### Activar el entorno virtual en PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalar las dependencias

```powershell
python -m pip install -r componente_modelo/requirements.txt
```

## 5. Ejecución del proyecto

### Entrenar y evaluar el modelo

```powershell
python componente_modelo/src/modelo_supervisado.py
```

Este programa carga los datos, realiza la separación de escenarios,
entrena el árbol de regresión, busca los mejores hiperparámetros
y evalúa las predicciones.

También genera los archivos CSV con los resultados y la
representación gráfica de los primeros niveles del árbol.

La ejecución puede tardar algunos minutos debido a la búsqueda
de hiperparámetros.

### Generar las gráficas

```powershell
python componente_modelo/src/graficas.py
```

Este archivo utiliza los resultados guardados durante el
entrenamiento para generar las gráficas de evaluación sin
necesidad de volver a entrenar el modelo.

### Ejecutar las pruebas automatizadas

```powershell
python -m unittest discover -s componente_modelo/tests -v
```

Las pruebas utilizan los archivos generados anteriormente.
Por esta razón, si se ejecuta el proyecto desde cero, se debe
entrenar primero el modelo.

## 6. Metodología

### Separación de los datos

Cada escenario contiene diez recorridos que comparten algunas
condiciones, como el día, la hora y el clima.

Para evitar que los datos de un mismo escenario quedaran
distribuidos entre entrenamiento y prueba, utilizamos
`GroupShuffleSplit` con una semilla de 42.

| Conjunto | Registros | Escenarios | Porcentaje |
|---|---:|---:|---:|
| Entrenamiento | 10.000 | 1.000 | 80 % |
| Prueba | 2.500 | 250 | 20 % |
| Total | 12.500 | 1.250 | 100 % |

Se comprobó que ambos conjuntos tuvieran cero escenarios
compartidos.

### Preparación de las variables

Las variables correspondientes al día de la semana y al clima
se transformaron mediante `OneHotEncoder`.

Las variables numéricas conservaron sus valores originales.

Utilizamos `ColumnTransformer` y `Pipeline` para integrar la
preparación de los datos con el entrenamiento del modelo y
evitar que la transformación aprendiera información del
conjunto de prueba.

### Entrenamiento

Se utilizó `DecisionTreeRegressor` porque el objetivo del
proyecto es estimar un valor numérico continuo, en este caso
el tiempo de recorrido en minutos.

El primer árbol se entrenó con sus parámetros predeterminados.
Al revisar los resultados encontramos que alcanzaba una
profundidad de 32 y tenía 9.940 hojas para 10.000 registros
de entrenamiento.

Esta situación, junto con la diferencia entre los errores de
entrenamiento y validación, mostró evidencia de sobreajuste.

### Validación cruzada

Para evaluar el modelo se utilizó `GroupKFold` con cinco
particiones, manteniendo separados los escenarios durante
cada iteración.

Las métricas seleccionadas fueron:

- MAE: error absoluto medio.
- RMSE: raíz del error cuadrático medio.
- R²: coeficiente de determinación.

### Optimización de hiperparámetros

Utilizamos `GridSearchCV` para evaluar diferentes configuraciones
del árbol de regresión.

| Hiperparámetro | Valores evaluados |
|---|---|
| max_depth | 4, 6, 8, 10, 12, 15, None |
| min_samples_split | 2, 5, 10 |
| min_samples_leaf | 1, 5, 10, 20, 50 |

En total se evaluaron 105 combinaciones mediante cinco
particiones de validación cruzada, lo que representó
525 ajustes durante la búsqueda.

Se seleccionó la combinación con menor MAE promedio
de validación.

### Mejores hiperparámetros

| Parámetro | Valor seleccionado |
|---|---:|
| max_depth | 8 |
| min_samples_split | 2 |
| min_samples_leaf | 20 |
| random_state | 42 (fijo) |

## 7. Resultados

### Comparación del modelo inicial y el optimizado

| Característica | Inicial | Optimizado |
|---|---:|---:|
| Profundidad | 32 | 8 |
| Número de hojas | 9.940 | 179 |
| MAE entrenamiento | 0,0022 | 0,4221 |
| MAE validación | 0,6325 | 0,4544 |
| RMSE entrenamiento | 0,0361 | 0,6476 |
| RMSE validación | 0,9794 | 0,7029 |
| R² entrenamiento | 0,9999 | 0,9787 |
| R² validación | 0,9512 | 0,9748 |

Los valores de entrenamiento y validación corresponden
a los promedios obtenidos durante la validación cruzada.

Después de limitar la profundidad y establecer un mínimo de
observaciones por hoja, conseguimos reducir la complejidad
del árbol y disminuir el error de validación.

### Evaluación final

Una vez seleccionados los hiperparámetros, evaluamos el
modelo utilizando los 2.500 registros reservados para prueba.

Para conocer el aporte del aprendizaje supervisado, comparamos
las predicciones con los tiempos fijos de la red original.

| Métrica | Modelo base | Árbol optimizado |
|---|---:|---:|
| MAE (min) | 1,6072 | 0,4493 |
| RMSE (min) | 2,3471 | 0,6991 |
| R² | 0,7237 | 0,9755 |
| Error absoluto medio (s) | 96,43 | 26,96 |

El árbol optimizado consiguió reducir el MAE en un 72,05 %
y el RMSE en un 70,22 % respecto al modelo base.

En términos prácticos, el error absoluto promedio pasó de
aproximadamente 96 segundos a 27 segundos por recorrido.

## 8. Visualización de los resultados

### Tiempos simulados y predichos

![Comparación de tiempos](resultados/01_simulados_vs_predichos.png)

La mayoría de las predicciones se concentra alrededor de la
línea de referencia. También se observa una mayor dispersión
en los recorridos de mayor duración.

### Comparación de errores

![Comparación de métricas](resultados/02_comparacion_metricas.png)

El árbol optimizado presenta menores errores que el modelo
basado en los tiempos fijos de la red original.

### Distribución de los errores

![Distribución de errores](resultados/03_distribucion_errores.png)

| Estadística | Resultado (min) |
|---|---:|
| Media | 0,0245 |
| Mediana | 0,0119 |
| Desviación estándar | 0,6988 |
| Error mínimo | -3,6285 |
| Error máximo | 3,7801 |

La distribución se concentra alrededor de cero. El error
medio indica una ligera tendencia global a subestimar los
tiempos de recorrido.

### Importancia de las variables

![Importancia de variables](resultados/04_importancia_variables.png)

| Variable | Importancia relativa |
|---|---:|
| Tiempo base | 93,2838 % |
| Tráfico | 5,1243 % |
| Ocupación | 1,1478 % |
| Clima | 0,3942 % |
| Hora | 0,0482 % |
| Día de la semana | 0,0018 % |

El tiempo base fue la variable con mayor importancia dentro
del árbol, seguido por el tráfico y la ocupación.

Estos resultados son coherentes con la manera en que se
generaron los datos sintéticos. Las importancias representan
la contribución de las variables a la reducción de la impureza
del árbol y no permiten establecer relaciones causales.

### Árbol de regresión

![Árbol de regresión](resultados/05_arbol_regresion.png)

La primera regla aprendida por el árbol consiste en comprobar
si el tiempo base del recorrido es menor o igual a 7,5 minutos.

En los siguientes niveles aparecen condiciones relacionadas
con el tráfico, la ocupación y el clima.

Para facilitar la lectura se representa únicamente el árbol
hasta la profundidad 3. El modelo completo tiene una profundidad
de 8 y un total de 179 hojas.

## 9. Pruebas automatizadas

Se desarrollaron diez pruebas utilizando la librería `unittest`
para comprobar los datos y los resultados exportados por el
modelo.

| ID | Prueba | Resultado |
|---|---|---|
| P01 | Integridad del dataset | Aprobada |
| P02 | Ausencia de valores faltantes | Aprobada |
| P03 | División de entrenamiento y prueba | Aprobada |
| P04 | Separación de escenarios | Aprobada |
| P05 | Cantidad de predicciones | Aprobada |
| P06 | Predicciones positivas y finitas | Aprobada |
| P07 | Mejora del MAE | Aprobada |
| P08 | Mejora del RMSE | Aprobada |
| P09 | Mejora del R² | Aprobada |
| P10 | Consistencia del cálculo de errores | Aprobada |

Las diez pruebas fueron satisfactorias durante la ejecución local.

El código y las evidencias pueden consultarse en los siguientes
archivos:

- [Código de las pruebas](tests/test_modelo.py)
- [Resultados de las pruebas](resultados/pruebas_modelo.txt)
- [Predicciones del modelo](resultados/predicciones.csv)
- [Escenarios de entrenamiento](resultados/escenarios_train.csv)
- [Escenarios de prueba](resultados/escenarios_test.csv)
- [Importancia de las variables](resultados/importancia_variables.csv)

## 10. Limitaciones

La principal limitación del proyecto es que los datos fueron
generados mediante una simulación. Tanto el comportamiento del
tráfico como la influencia del clima y la ocupación responden
a los supuestos definidos durante la construcción del dataset.

Por esta razón, los resultados obtenidos permiten evaluar el
funcionamiento del modelo dentro de los escenarios simulados.
Para determinar su rendimiento en el sistema MIO sería necesario
entrenarlo y evaluarlo con registros reales de operación.

Otra limitación es el tamaño de la red didáctica, que contiene
cinco estaciones y diez tramos dirigidos.

## 11. Conclusiones

Durante el desarrollo encontramos que permitir que un árbol
crezca sin restricciones puede producir resultados muy buenos
en entrenamiento, pero también aumentar el error cuando se
presentan nuevos escenarios.

La optimización permitió reducir la profundidad del árbol de
32 a 8 y mejorar los resultados de validación cruzada.

Finalmente, la comparación con los tiempos fijos mostró que
considerar las condiciones del recorrido permite obtener
estimaciones más cercanas a los tiempos simulados.

Como trabajo futuro se plantea integrar las predicciones con
el algoritmo de Dijkstra para calcular rutas utilizando pesos
dinámicos, conservando las reglas de disponibilidad de las
estaciones.

## 12. Autores

- Juan Sebastián Borraez Vivas: entrenamiento, optimización,
  evaluación, visualización y pruebas del modelo.
- Juan Pablo Guerrero Patiño: fuentes de información, generación
  de datos, validación, análisis exploratorio y fundamentos.

Corporación Universitaria Iberoamericana  
Ingeniería en Ciencia de Datos  
Inteligencia Artificial  
Diciembre de 2026

## 13. Referencias

Palma Méndez, J. T., y Marín Morales, R. (2008).
*Inteligencia artificial: métodos, técnicas y aplicaciones*.
McGraw-Hill.

Scikit-learn developers. (s. f.). *Decision trees*.
https://scikit-learn.org/stable/modules/tree.html

Scikit-learn developers. (s. f.). *GridSearchCV*.
https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GridSearchCV.html

Scikit-learn developers. (s. f.). *GroupKFold*.
https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html
# Sistema inteligente de transporte masivo MIO

**Corporación Universitaria Iberoamericana**  
Ingeniería en Ciencia de Datos  
Inteligencia Artificial  
Diciembre de 2026

## Integrantes

- Juan Sebastián Borraez Vivas
- Juan Pablo Guerrero Patiño

**Docente:** Joaquín Sánchez

## 1. Descripción del proyecto

Este proyecto busca aplicar diferentes técnicas de inteligencia
artificial a un problema cotidiano del transporte masivo de
Santiago de Cali.

Inicialmente desarrollamos un sistema capaz de encontrar la ruta
de menor tiempo entre dos estaciones utilizando reglas lógicas,
representación del conocimiento mediante grafos y el algoritmo
de Dijkstra.

Durante el desarrollo encontramos una limitación. Los tiempos
asignados a cada conexión eran fijos, aunque las condiciones de
un recorrido pueden cambiar considerablemente dependiendo de la
hora, el tráfico, la ocupación del vehículo y el clima.

Para abordar esta situación incorporamos un componente de
aprendizaje supervisado que permite estimar los tiempos de
recorrido mediante un árbol de regresión.

El proyecto utiliza una red didáctica inspirada en el MIO de
Cali y datos sintéticos generados con fines académicos.

## 2. Entregables de la actividad 5

Los siguientes enlaces permiten acceder directamente a los
archivos correspondientes a la actividad de aprendizaje
supervisado.

| Entregable | Enlace |
|---|---|
| Fuentes de información | [Consultar fuentes](componente_datos/docs/fuentes.csv) |
| Dataset de transporte | [Descargar CSV](componente_datos/data/dataset_transporte.csv) |
| Diccionario de datos | [Consultar diccionario](componente_datos/docs/diccionario_datos.csv) |
| Generación del dataset | [Código Python](componente_datos/src/generar_dataset.py) |
| Validación de datos | [Código Python](componente_datos/src/validar_dataset.py) |
| Análisis exploratorio | [Código Python](componente_datos/src/analisis_exploratorio.py) |
| Modelo de aprendizaje supervisado | [Código Python](componente_modelo/src/modelo_supervisado.py) |
| Generación de gráficas | [Código Python](componente_modelo/src/graficas.py) |
| Descripción de los datos | [Documento PDF](componente_datos/docs/descripcion_datos.pdf) |
| Validación del dataset | [Documento PDF](componente_datos/docs/validacion_datos.pdf) |
| Informe de pruebas del modelo | [Documento PDF](componente_modelo/docs/Informe_pruebas_MIO.pdf) |
| Informe de pruebas editable | [Documento Word](componente_modelo/docs/Informe_pruebas_MIO.docx) |
| Pruebas automatizadas | [Código Python](componente_modelo/tests/test_modelo.py) |
| Evidencia de las pruebas | [Resultados TXT](componente_modelo/resultados/pruebas_modelo.txt) |
| Mapa conceptual | [Documento PDF](componente_datos/docs/mapa_conceptual.pdf) |
| Video explicativo | Pendiente de publicación |

## 3. Organización del repositorio

El proyecto se encuentra dividido en tres componentes principales.

| Componente | Descripción |
|---|---|
| [Sistema de rutas](src/) | Representación del conocimiento, reglas y búsqueda de rutas |
| [Componente de datos](componente_datos/) | Generación, validación y análisis de los datos |
| [Componente del modelo](componente_modelo/) | Entrenamiento, optimización y evaluación del árbol de regresión |

### Documentación de cada componente

- [Documentación del sistema de rutas](documentacion/pruebas2.md)
- [README del componente de datos](componente_datos/README.md)
- [README del modelo supervisado](componente_modelo/README.md)

## 4. Sistema de búsqueda de rutas

En la primera etapa del proyecto representamos una red de
transporte mediante un grafo ponderado. Cada estación corresponde
a un nodo y cada conexión tiene asociado un tiempo de recorrido
expresado en minutos.

El sistema aplica reglas de disponibilidad antes de ejecutar el
algoritmo de Dijkstra, permitiendo excluir estaciones cerradas
y determinar si existe una ruta disponible entre dos puntos.

### Red de transporte utilizada

| Estación de origen | Estación de destino | Tiempo base |
|---|---|---:|
| A | B | 4 min |
| A | C | 2 min |
| C | B | 1 min |
| B | D | 5 min |
| C | D | 10 min |

Las conexiones son bidireccionales, por lo que contamos con diez
tramos dirigidos. La estación E permanece aislada para comprobar
el comportamiento del sistema cuando no existe una ruta disponible.

### Representación de la red

```mermaid
graph LR
    A((A)) <-->|4 min| B((B))
    A <-->|2 min| C((C))
    C <-->|1 min| B
    B <-->|5 min| D((D))
    C <-->|10 min| D
    E((E))
```

### Archivos principales

| Archivo | Función |
|---|---|
| [red_ejemplo.py](data/red_ejemplo.py) | Estaciones, conexiones y tiempos originales |
| [conocimiento.py](src/conocimiento.py) | Representación del conocimiento y reglas |
| [grafo.py](src/grafo.py) | Construcción del grafo |
| [rutas.py](src/rutas.py) | Implementación del algoritmo de Dijkstra |
| [main.py](src/main.py) | Interfaz de ejecución mediante consola |

### Resultados esperados

| Escenario | Ruta encontrada | Tiempo |
|---|---|---:|
| Funcionamiento normal | A → C → B → D | 8 min |
| Estación C cerrada | A → B → D | 9 min |
| Estación E como origen hacia D | Sin ruta disponible | No aplica |

Las evidencias de las pruebas realizadas durante esta etapa
pueden consultarse en la carpeta [evidencias](evidencias/).

## 5. Componente de datos

Para desarrollar el modelo supervisado necesitábamos información
que relacionara los tiempos de recorrido con las condiciones de
operación de cada viaje.

Se consultaron fuentes públicas relacionadas con el transporte
masivo de Cali. Debido a las características de nuestra red
didáctica y a la disponibilidad de información, se decidió
generar una muestra sintética utilizando Python.

### Características del dataset

| Característica | Cantidad |
|---|---:|
| Registros | 12.500 |
| Escenarios | 1.250 |
| Variables | 11 |
| Estaciones | 5 |
| Conexiones bidireccionales | 5 |
| Tramos dirigidos | 10 |
| Valores faltantes | 0 |
| Controles de calidad aprobados | 16 de 16 |

La generación de los datos utiliza una semilla aleatoria de 42
para facilitar la reproducción de los resultados.

### Variables utilizadas para el entrenamiento

| Variable | Descripción |
|---|---|
| tiempo_base_min | Tiempo nominal del tramo |
| dia_semana | Día del recorrido |
| hora | Hora de salida |
| trafico | Nivel de congestión |
| ocupacion_pct | Porcentaje de ocupación del vehículo |
| clima | Condición meteorológica |

La variable objetivo es `tiempo_recorrido_min`, correspondiente
al tiempo simulado de desplazamiento entre dos estaciones.

El identificador `id_escenario` se utiliza para organizar la
separación de los datos.

### Análisis exploratorio

![Tiempo de recorrido por tramo](componente_datos/resultados/02_tramos.png)

![Influencia del tráfico](componente_datos/resultados/03_trafico.png)

Para consultar los supuestos de generación, el diccionario de
variables y los procedimientos de validación, se encuentra
disponible el siguiente documento.

[Descripción completa de los datos](componente_datos/docs/descripcion_datos.pdf)

## 6. Aprendizaje supervisado

En esta etapa buscamos responder la siguiente pregunta.

**¿Cuánto podemos mejorar la estimación de los tiempos de
recorrido si consideramos las condiciones de operación de
cada viaje?**

Seleccionamos un árbol de regresión debido a que la variable
que queremos estimar es numérica y continua. Además, este
algoritmo permite interpretar las decisiones tomadas durante
el proceso de predicción.

### Flujo de trabajo

```mermaid
flowchart TD
    A[Dataset de transporte] --> B[Validación de datos]
    B --> C[Separación por escenarios]
    C --> D[Entrenamiento 80 %]
    C --> E[Prueba final 20 %]
    D --> F[Preprocesamiento y árbol de regresión]
    F --> G[Validación cruzada]
    G --> H[Optimización con GridSearchCV]
    H --> I[Modelo optimizado]
    I --> J[Evaluación final]
    E --> J
    J --> K[Comparación con tiempos base]
```

### Separación de los datos

Cada escenario contiene diez recorridos que comparten algunas
condiciones de operación.

Para prevenir la fuga de información utilizamos GroupShuffleSplit,
manteniendo los registros de cada escenario dentro de un mismo
conjunto.

| Conjunto | Registros | Escenarios | Porcentaje |
|---|---:|---:|---:|
| Entrenamiento | 10.000 | 1.000 | 80 % |
| Prueba | 2.500 | 250 | 20 % |
| Total | 12.500 | 1.250 | 100 % |

Se verificó que existieran cero escenarios compartidos entre
entrenamiento y prueba.

### Técnicas utilizadas

- OneHotEncoder para las variables categóricas.
- ColumnTransformer para preparar las variables.
- Pipeline para integrar el preprocesamiento y el modelo.
- DecisionTreeRegressor para estimar los tiempos de recorrido.
- GroupKFold para la validación cruzada.
- GridSearchCV para la optimización de hiperparámetros.

## 7. Entrenamiento y optimización

El primer árbol alcanzó una profundidad de 32 y generó 9.940
hojas a partir de 10.000 registros de entrenamiento.

Al comparar sus resultados de entrenamiento y validación
encontramos evidencia de sobreajuste. Por esta razón decidimos
evaluar diferentes configuraciones que permitieran reducir la
complejidad del modelo.

Se probaron 105 combinaciones de hiperparámetros mediante una
validación cruzada de cinco particiones, realizando un total
de 525 ajustes durante la búsqueda.

### Hiperparámetros seleccionados

| Hiperparámetro | Valor |
|---|---:|
| max_depth | 8 |
| min_samples_leaf | 20 |
| min_samples_split | 2 |
| random_state | 42 (fijo) |

### Comparación del modelo inicial y el optimizado

| Característica | Inicial | Optimizado |
|---|---:|---:|
| Profundidad | 32 | 8 |
| Número de hojas | 9.940 | 179 |
| MAE de validación | 0,6325 | 0,4544 |
| RMSE de validación | 0,9794 | 0,7029 |
| R² de validación | 0,9512 | 0,9748 |

La optimización permitió reducir el MAE de validación en
aproximadamente un 28,16 %, utilizando un árbol de menor
complejidad.

### Representación del árbol de regresión

![Árbol de regresión](componente_modelo/resultados/05_arbol_regresion.png)

La primera regla aprendida por el árbol consiste en comprobar
si el tiempo base del recorrido es menor o igual a 7,5 minutos.

Posteriormente aparecen decisiones relacionadas con el tráfico,
la ocupación y el clima.

La gráfica muestra únicamente los primeros niveles del árbol
para facilitar su lectura.

## 8. Resultados de la evaluación final

Después de seleccionar la mejor configuración, evaluamos el
modelo sobre los 2.500 registros reservados para la prueba final.

Como referencia utilizamos los tiempos fijos empleados
originalmente por el sistema de búsqueda de rutas.

| Métrica | Modelo base | Árbol optimizado |
|---|---:|---:|
| MAE (min) | 1,6072 | 0,4493 |
| RMSE (min) | 2,3471 | 0,6991 |
| R² | 0,7237 | 0,9755 |
| Error absoluto medio (s) | 96,43 | 26,96 |

### Mejoras obtenidas

- Reducción del MAE del 72,05 %.
- Reducción del RMSE del 70,22 %.
- Coeficiente de determinación de 0,9755.
- Disminución del error absoluto promedio de 96,43 a
  26,96 segundos por recorrido.

### Comparación de tiempos simulados y predichos

![Tiempos simulados y predichos](componente_modelo/resultados/01_simulados_vs_predichos.png)

Las predicciones se concentran alrededor de la línea de
referencia, aunque se observa una mayor dispersión en los
recorridos de mayor duración.

### Comparación de errores entre modelos

![Comparación de errores](componente_modelo/resultados/02_comparacion_metricas.png)

El árbol optimizado presenta una disminución considerable
de ambos indicadores de error frente a los tiempos fijos
de la red original.

### Distribución de los errores

![Distribución de errores](componente_modelo/resultados/03_distribucion_errores.png)

La distribución presenta una concentración alrededor de cero.
El error medio obtenido fue de 0,0245 minutos, equivalente a
una subestimación promedio de 1,47 segundos.

### Importancia de las variables

![Importancia de las variables](componente_modelo/resultados/04_importancia_variables.png)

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

Estos resultados están relacionados con los supuestos utilizados
durante la generación de los datos sintéticos.

## 9. Pruebas realizadas

El proyecto cuenta con pruebas para comprobar el funcionamiento
del sistema de rutas, la calidad de los datos y los resultados
del modelo supervisado.

### Validación del dataset

Se realizaron 16 controles de calidad que incluyen la revisión
de registros duplicados, valores faltantes, rangos permitidos,
coherencia de los tramos y reproducibilidad.

[Consultar resultados de validación](componente_datos/resultados/validacion.txt)

### Pruebas automatizadas del modelo

| ID | Descripción | Resultado |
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
| P10 | Consistencia de los errores | Aprobada |

**Resultado de la ejecución registrada**

- Pruebas ejecutadas: 10.
- Pruebas aprobadas: 10.
- Pruebas fallidas: 0.
- Tiempo de ejecución: 0,163 segundos.

Las pruebas automatizadas verifican los archivos y resultados
exportados previamente por el modelo.

[Consultar informe completo de pruebas](componente_modelo/docs/Informe_pruebas_MIO.pdf)

## 10. Instalación y ejecución

El proyecto de aprendizaje supervisado fue desarrollado
utilizando Python 3.13 en Windows.

Los comandos deben ejecutarse desde la carpeta principal
del repositorio.

### Descargar el repositorio

```powershell
git clone https://github.com/juansebo93/Sistema_rutas_MIO.git
cd Sistema_rutas_MIO
```

### Crear el entorno virtual

```powershell
python -m venv .venv
```

### Activar el entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalar las dependencias

```powershell
python -m pip install -r componente_modelo/requirements.txt
```

### Ejecutar el sistema original de rutas

Consultar una ruta entre A y D.

```powershell
python -m src.main A D
```

Consultar la ruta con la estación C cerrada.

```powershell
python -m src.main A D --cerrar C
```

Comprobar el comportamiento de una estación aislada.

```powershell
python -m src.main E D
```

Ejecutar las pruebas del sistema de rutas.

```powershell
python -m unittest discover -s tests -v
```

### Generar y validar el dataset

El dataset ya se encuentra incluido en el repositorio.

Si se desea reproducir su generación, se pueden ejecutar
los siguientes comandos. Estos actualizarán los archivos
de datos y los resultados correspondientes.

```powershell
python componente_datos/src/generar_dataset.py
python componente_datos/src/validar_dataset.py
python componente_datos/src/analisis_exploratorio.py
```

### Entrenar y evaluar el modelo supervisado

```powershell
python componente_modelo/src/modelo_supervisado.py
```

Durante la ejecución se realiza la búsqueda de hiperparámetros.
El tiempo necesario dependerá de las características del equipo.

### Generar las gráficas

```powershell
python componente_modelo/src/graficas.py
```

### Ejecutar las pruebas automatizadas

```powershell
python -m unittest discover -s componente_modelo/tests -v
```

## 11. Limitaciones y trabajo futuro

El proyecto utiliza una red de transporte simplificada y datos
generados mediante simulación. Las condiciones de tráfico,
ocupación y clima corresponden a supuestos académicos.

Los resultados obtenidos permiten evaluar el comportamiento
del modelo dentro de estos escenarios. Para determinar su
rendimiento en el sistema de transporte de Cali sería necesario
entrenarlo y evaluarlo con registros reales de operación.

Actualmente, el sistema de búsqueda de rutas y el modelo de
regresión funcionan como componentes independientes.

Entre las posibles mejoras del proyecto se encuentran:

- Incorporar información histórica de recorridos reales.
- Ampliar la cantidad de estaciones y conexiones.
- Integrar las predicciones con el algoritmo de Dijkstra.
- Considerar tiempos de espera y transbordos.
- Comparar el rendimiento con otros algoritmos de regresión.

## 12. Conclusiones

El desarrollo del proyecto permitió aplicar diferentes conceptos
de inteligencia artificial a un mismo problema de transporte.

Inicialmente utilizamos reglas y algoritmos de búsqueda para
determinar qué ruta ofrecía el menor tiempo de recorrido.
Posteriormente trabajamos con aprendizaje supervisado para
mejorar la estimación de esos tiempos.

Uno de los resultados más importantes fue comprobar que un
árbol de menor complejidad podía obtener mejores resultados
en escenarios nuevos. La optimización redujo considerablemente
el número de hojas y permitió disminuir el error de validación.

Finalmente, el árbol optimizado consiguió reducir el error
absoluto medio en un 72,05 % respecto a los tiempos fijos,
dentro de las condiciones simuladas.

## 13. Distribución del trabajo

| Integrante | Responsabilidades |
|---|---|
| Juan Pablo Guerrero Patiño | Fuentes de información, generación del dataset, validación de datos, análisis exploratorio, fundamentos y mapa conceptual |
| Juan Sebastián Borraez Vivas | Preparación de variables, entrenamiento, optimización, evaluación, gráficas, pruebas automatizadas y documentación del modelo |

Ambos integrantes participaron en el desarrollo del proyecto
de transporte y trabajaron mediante ramas individuales de Git.

### Historial de contribuciones

- [Historial del repositorio principal](https://github.com/juansebo93/Sistema_rutas_MIO/commits/main/)
- [Contribuciones del componente de datos](https://github.com/juansebo93/Sistema_rutas_MIO/commits/actividad-supervisada-juan-pablo/)
- [Contribuciones del modelo supervisado](https://github.com/juansebo93/Sistema_rutas_MIO/commits/actividad-supervisada-sebastian/)

## 14. Referencias

Benítez, R. (2014). *Inteligencia artificial avanzada*.
Editorial UOC.

Metro Cali S. A. (s. f.). *Busca rutas MIO*.
https://metrocali.gov.co/busca-rutas-mio/

Metro Cali S. A. (s. f.). *Datos abiertos*.
https://indicadores-y-metas-del-pdm-2020-2023-metrocali.hub.arcgis.com/

Palma Méndez, J. T., y Marín Morales, R. (2008).
*Inteligencia artificial: métodos, técnicas y aplicaciones*.
McGraw-Hill.

Scikit-learn developers. (s. f.). *Decision trees*.
https://scikit-learn.org/stable/modules/tree.html

Scikit-learn developers. (s. f.). *GridSearchCV*.
https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GridSearchCV.html

Scikit-learn developers. (s. f.). *GroupKFold*.
https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html
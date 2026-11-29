# Pruebas de integración y funcionamiento del sistema de rutas

## 1. Objetivo

El propósito de estas pruebas es comprobar el funcionamiento de un sistema inteligente de búsqueda de rutas, desarrollado en Python mediante una base de conocimiento basada en reglas y el algoritmo de Dijkstra.

Se busca verificar que el programa identifique rutas de costo mínimo, considere la disponibilidad de las estaciones y responda adecuadamente a situaciones como cierres, destinos inaccesibles y recorridos en los que el origen coincide con el destino.

## 2. Entorno de ejecución

Las pruebas se realizaron utilizando las siguientes herramientas:

- **Lenguaje de programación:** Python 3.11.1.
- **Entorno de desarrollo:** Visual Studio Code.
- **Sistema operativo:** Windows 11.
- **Biblioteca de pruebas:** `unittest` de Python.
- **Algoritmo de búsqueda:** Dijkstra.
- **Red de transporte:** modelo académico de cinco estaciones, identificadas mediante las letras A, B, C, D y E.

El programa representa las estaciones como nodos de un grafo dirigido y las conexiones como aristas con tiempos de desplazamiento asociados. Las reglas de la base de conocimiento determinan qué conexiones pueden utilizarse según su disponibilidad.

## 3. Casos de prueba y resultados

Se ejecutaron cuatro escenarios funcionales para evaluar la respuesta del sistema ante diferentes condiciones de operación.

| Caso | Resultado esperado | Resultado obtenido | Evaluación |
|---|---|---|---|
| Ruta de A hacia D | A → C → B → D, 8 minutos | A → C → B → D, 8 minutos | Cumple |
| Ruta de A hacia D con C cerrada | A → B → D, 9 minutos | A → B → D, 9 minutos | Cumple |
| Ruta de E hacia D | No existe ruta | No existe ruta disponible | Cumple |
| Ruta de A hacia A | 0 minutos | 0 minutos | Cumple |

### 3.1. Prueba 1. Búsqueda de la ruta de menor tiempo

**Comando ejecutado:**

`python -m src.main A D`

**Resultado obtenido:**

- Ruta: A → C → B → D.
- Tiempo total: 8 minutos.
- Estado: satisfactorio.

**Análisis:**

El algoritmo identificó que la ruta con el menor tiempo de desplazamiento no necesariamente corresponde a aquella que tiene menos conexiones.

En este caso, viajar directamente de A hacia B requiere cuatro minutos. Sin embargo, utilizar la secuencia A → C → B requiere solamente tres minutos, distribuidos de la siguiente manera:

- A → C: 2 minutos.
- C → B: 1 minuto.
- B → D: 5 minutos.

Por tanto, el tiempo total del recorrido seleccionado es:

**T = 2 + 1 + 5 = 8 minutos.**

En comparación, la alternativa A → B → D requiere:

**T = 4 + 5 = 9 minutos.**

Dijkstra selecciona la primera alternativa porque tiene un costo acumulado menor, considerando los tiempos de las conexiones disponibles.

**Evidencia:**

![Prueba 1. Ruta normal](../evidencias/01_ruta_normal.png)

*Figura 1. Resultado de la búsqueda de ruta entre A y D sin restricciones. Elaboración propia.*

### 3.2. Prueba 2. Cierre de la estación C

**Comando ejecutado:**

`python -m src.main A D --cerrar C`

**Resultado obtenido:**

- Ruta: A → B → D.
- Tiempo total: 9 minutos.
- Estado: satisfactorio.

**Análisis:**

Al cerrar la estación C, la base de conocimiento excluye las conexiones que dependen de dicha estación.

Como consecuencia, la ruta A → C → B → D deja de estar disponible. El algoritmo busca nuevamente entre las conexiones habilitadas y encuentra la alternativa A → B → D.

El tiempo aumenta de ocho a nueve minutos, lo que representa una diferencia de un minuto.

Este resultado permite comprobar que las reglas de disponibilidad influyen directamente sobre la construcción del grafo y, por consiguiente, sobre la ruta seleccionada.

**Evidencia:**

![Prueba 2. Estación C cerrada](../evidencias/02_estacion_c_cerrada.png)

*Figura 2. Resultado de la búsqueda con la estación C cerrada. Elaboración propia.*

### 3.3. Prueba 3. Estación sin conexión disponible

**Comando ejecutado:**

`python -m src.main E D`

**Resultado obtenido:**

El programa indicó que no existe una ruta disponible con las reglas vigentes.

**Análisis:**

La estación E se encuentra registrada en la red, pero no dispone de conexiones que permitan alcanzar el destino D.

El programa identifica esta condición y devuelve un mensaje indicando que no existe un recorrido posible.

Este comportamiento es importante porque evita presentar rutas inexistentes y permite distinguir entre una estación registrada y una estación conectada con el destino solicitado.

**Evidencia:**

![Prueba 3. Estación aislada](../evidencias/03_estacion_aislada.png)

*Figura 3. Respuesta del programa ante una estación sin ruta disponible. Elaboración propia.*

### 3.4. Prueba 4. Origen y destino iguales

**Comando ejecutado:**

`python -m src.main A A`

**Resultado obtenido:**

- Ruta: A.
- Tiempo total: 0 minutos.
- Estado: satisfactorio.

**Análisis:**

Cuando el origen coincide con el destino, no se requiere recorrer ninguna conexión.

Por esta razón, el costo mínimo es cero y el programa devuelve únicamente la estación A.

Este caso permite comprobar que el algoritmo maneja correctamente una condición límite sin realizar desplazamientos innecesarios.

**Evidencia:**

![Prueba 4. Origen igual al destino](../evidencias/04_origen_destino.png)

*Figura 4. Resultado cuando el origen y el destino son iguales. Elaboración propia.*

## 4. Pruebas automatizadas

Además de los escenarios manuales, se ejecutaron las pruebas automatizadas implementadas mediante la biblioteca `unittest`.

**Comando de ejecución:**

`python -m unittest discover -s tests -v`

### 4.1. Pruebas originales

Inicialmente se ejecutó el conjunto de pruebas existente en el proyecto.

**Resultado: 11 pruebas ejecutadas y aprobadas.**

Estas pruebas evalúan diferentes condiciones de funcionamiento del sistema, incluidas restricciones de conexión y situaciones especiales de búsqueda.

**Evidencia:**

![Pruebas originales](../evidencias/05_pruebas_originales.png)

*Figura 5. Ejecución satisfactoria de las once pruebas automatizadas originales. Elaboración propia.*

### 4.2. Ampliación de las pruebas de integración

Posteriormente, se incorporaron dos pruebas adicionales en el archivo `tests/test_integracion.py`, con el objetivo de comprobar la ejecución completa del programa desde su interfaz de línea de comandos.

Las pruebas añadidas verifican:

1. Que el programa calcule satisfactoriamente el recorrido de A hacia D y reporte un tiempo de ocho minutos.
2. Que, al cerrar la estación C, el programa se ejecute satisfactoriamente y reporte un tiempo de nueve minutos.

Estas pruebas también comprueban que el proceso termine sin errores de ejecución.

Después de incorporar las nuevas pruebas, se ejecutó nuevamente el conjunto completo.

**Resultado final:**

- Pruebas ejecutadas: 13.
- Pruebas aprobadas: 13.
- Fallos reportados: 0.
- Errores reportados: 0.

El resultado obtenido en la terminal fue:

`Ran 13 tests in 0.173s`

`OK`

**Evidencia:**

![Pruebas de integración](../evidencias/06_pruebas_integracion.png)

*Figura 6. Ejecución satisfactoria de las trece pruebas automatizadas. Elaboración propia.*

## 5. Interpretación de los resultados

Los resultados muestran que el sistema responde de manera consistente en los escenarios evaluados.

En la primera prueba, el algoritmo selecciona la ruta con menor tiempo acumulado, aunque esta contenga más conexiones que otra alternativa disponible.

En la segunda prueba, el cierre de una estación modifica el conjunto de desplazamientos permitidos y ocasiona un cambio en la ruta seleccionada.

Los escenarios adicionales muestran que el programa identifica correctamente la ausencia de una ruta y reconoce que el costo de desplazamiento es cero cuando el origen coincide con el destino.

Por su parte, la ejecución satisfactoria de las trece pruebas automatizadas aporta evidencia de que los comportamientos comprobados funcionan bajo las condiciones evaluadas.

Sin embargo, estos resultados no permiten garantizar por sí solos la ausencia de errores en todas las posibles configuraciones de la red.

## 6. Limitaciones del sistema

El proyecto utiliza una red didáctica inspirada en el sistema de transporte masivo MIO de Santiago de Cali.

Las estaciones están representadas mediante letras y los tiempos de desplazamiento corresponden a valores definidos para el ejercicio académico.

Por lo tanto, el sistema no debe interpretarse como un planificador validado para la totalidad de las rutas reales del MIO.

Adicionalmente, las pruebas realizadas se concentran en un conjunto específico de conexiones y escenarios. La evaluación de una red real requeriría información actualizada sobre las rutas, horarios, frecuencias, transbordos y condiciones operativas del transporte.

## 7. Conclusiones

Las pruebas realizadas permiten establecer que el sistema cumple satisfactoriamente los casos funcionales evaluados.

El algoritmo de Dijkstra identifica recorridos de costo mínimo en la red de prueba, considerando los tiempos de las conexiones y las restricciones de disponibilidad.

Se comprobó que el cierre de una estación puede modificar la ruta seleccionada y aumentar el tiempo total del desplazamiento.

También se verificó que el programa responde adecuadamente cuando no existe una ruta disponible o cuando el origen coincide con el destino.

Finalmente, la ejecución satisfactoria de trece pruebas automatizadas aporta evidencia adicional de funcionamiento y reproducibilidad de los casos comprobados.

En conjunto, el ejercicio permitió relacionar la representación del conocimiento mediante reglas, la teoría de grafos y los algoritmos de búsqueda de costo mínimo con una aplicación de planificación de rutas de transporte.
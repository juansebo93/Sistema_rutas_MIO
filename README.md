# Sistema inteligente de rutas - Actividad 3 de IA

**IMPORTANTE:** Este repositorio es un KIT DIDACTICO con una **red sintetica A-E**. No contiene conexiones ni tiempos reales del MIO. Antes de entregar, los estudiantes deben reemplazar/ampliar los datos con informacion verificable de Metro Cali, registrar fecha y fuente, y mantener el conjunto sintetico para pruebas de regresion.

## Objetivo
Proponer una ruta con **menor tiempo total modelado** entre dos estaciones, mediante hechos, reglas logicas y busqueda en un grafo ponderado.

## Requisitos
- Python 3.10 o posterior. No requiere bibliotecas externas.

## Iniciar
1. Abrir una terminal en la carpeta `sistema_rutas_mio`.
2. Ejecutar: `python -m src.main A D`.
3. Probar cierre: `python -m src.main A D --cerrar C`.
4. Ejecutar pruebas: `python -m unittest discover -s tests -v`.

## Resultado esperado en la red sintetica
- Ruta `A -> C -> B -> D`, 8 minutos.
- Con C cerrada: `A -> B -> D`, 9 minutos.
- Con estacion E aislada: no existe ruta a D.

## Arquitectura y reglas
- `data/red_ejemplo.json`: hechos de ejemplo.
- `src/conocimiento.py`: reglas R1, R2 y R3.
- `src/grafo.py`: red inferida con lista de adyacencia.
- `src/rutas.py`: Dijkstra para menor tiempo total.
- `src/main.py`: consola.
- `tests/`: pruebas unitarias.

## Limitaciones
No incluye horarios, demanda, GPS, trafico, espera, sentido real, ni transbordos detallados. El valor "minutos" corresponde al conjunto de demostracion y no es un tiempo oficial. No presentar como sistema operativo del MIO.

## Fuentes a consultar para adaptar a Cali
- Busca Rutas MIO: https://metrocali.gov.co/busca-rutas-mio/
- Rutas MIO: https://metrocali.gov.co/app/views/rutas/index.html
- Libro de la asignatura: Benitez, R. (2014), Inteligencia artificial avanzada, Editorial UOC.

## Autoria de cada integrante
Anotar aqui nombre, modulos realizados, commits y enlace a video. Cada integrante debe crear commits propios y explicar su contribucion en el video.

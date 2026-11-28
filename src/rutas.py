"""Camino de menor tiempo con Dijkstra, pesos positivos."""
from heapq import heappop, heappush
from math import inf


def mejor_ruta(grafo, origen, destino):
    """Devuelve (lista_estaciones, minutos); (None, inf) si no hay ruta."""
    if origen not in grafo:
        raise ValueError(f"Estación de origen desconocida o cerrada: {origen}")
    if destino not in grafo:
        raise ValueError(f"Estación de destino desconocida o cerrada: {destino}")
    distancias = {origen: 0.0}
    previos = {}
    pendientes = [(0.0, origen)]
    while pendientes:
        costo, actual = heappop(pendientes)
        # Puede quedar en la cola un camino anterior que tardaba más.
        if costo > distancias.get(actual, inf):
            continue
        if actual == destino:
            break
        for vecino, minutos in grafo[actual]:
            nuevo_costo = costo + minutos
            if nuevo_costo < distancias.get(vecino, inf):
                distancias[vecino] = nuevo_costo
                previos[vecino] = actual
                heappush(pendientes, (nuevo_costo, vecino))
    if destino not in distancias:
        return (None, inf)
    # Sabemos desde dónde llegamos a cada estación. Así reconstruimos el viaje al revés.
    camino = [destino]
    while camino[-1] != origen:
        camino.append(previos[camino[-1]])
    return (list(reversed(camino)), distancias[destino])

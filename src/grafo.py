"""Representa el conocimiento inferido como grafo de adyacencia."""
from .conocimiento import inferir_desplazamientos


def construir_grafo(base):
    estaciones = set(base["estaciones"])
    cerradas = set(base.get("estaciones_cerradas", []))
    # E está abierta aunque no tenga conexiones. Su lista de vecinos queda vacía.
    grafo = {estacion: [] for estacion in sorted(estaciones - cerradas)}
    for origen, destino, minutos in inferir_desplazamientos(base):
        grafo[origen].append((destino, minutos))
    return grafo

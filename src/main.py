"""Interfaz de consola: python -m src.main A D [--cerrar C]."""
import argparse
import json
from copy import deepcopy
from data.red_ejemplo import RED
from .grafo import construir_grafo
from .rutas import mejor_ruta


def ejecutar():
    parser = argparse.ArgumentParser(description="Buscador didáctico de rutas")
    parser.add_argument("origen", help="Letra de la estación de origen")
    parser.add_argument("destino", help="Letra de la estación de destino")
    parser.add_argument("--datos", help="Red externa en JSON (opcional)")
    parser.add_argument("--cerrar", action="append", default=[], metavar="ESTACION")
    args = parser.parse_args()
    try:
        # Cada consulta empieza con su propia copia de la red.
        base = deepcopy(RED)
        if args.datos:
            with open(args.datos, encoding="utf-8") as archivo:
                base = json.load(archivo)
        base["estaciones_cerradas"] = [*base.get("estaciones_cerradas", []), *args.cerrar]
        grafo = construir_grafo(base)
        camino, costo = mejor_ruta(grafo, args.origen, args.destino)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Error: {error}\n")
    if camino is None:
        print("No existe una ruta disponible con las reglas vigentes.")
    else:
        print("Ruta óptima:", " -> ".join(camino))
        print(f"Tiempo total estimado: {costo:g} minutos")


if __name__ == "__main__":
    ejecutar()

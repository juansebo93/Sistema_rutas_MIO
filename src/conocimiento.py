"""Reglas que determinan qué tramos se pueden usar en un viaje."""


def inferir_desplazamientos(base):
    estaciones = set(base["estaciones"])
    cerradas = set(base.get("estaciones_cerradas", []))
    if not cerradas.issubset(estaciones):
        raise ValueError("Hay estaciones cerradas que no existen")
    for conexion in base["conexiones"]:
        origen, destino = conexion["origen"], conexion["destino"]
        if origen not in estaciones or destino not in estaciones:
            raise ValueError(f"Conexión desconocida: {origen}-{destino}")
        minutos = conexion["minutos"]
        if isinstance(minutos, bool) or not isinstance(minutos, (int, float)) or minutos <= 0:
            raise ValueError("Cada tramo debe tener minutos numéricos positivos")
        if not conexion.get("activa", True):
            continue
        # Si C está cerrada, también se descartan los tramos que llegan a C.
        if origen in cerradas or destino in cerradas:
            continue
        yield (origen, destino, float(minutos))
        # Un tramo de ida y vuelta se guarda una sola vez en los datos.
        if conexion.get("bidireccional", False):
            yield (destino, origen, float(minutos))

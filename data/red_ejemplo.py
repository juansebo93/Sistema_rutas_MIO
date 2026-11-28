"""Red de cinco estaciones que usamos para probar las rutas a mano."""

RED = {
    "estaciones": ["A", "B", "C", "D", "E"],
    "estaciones_cerradas": [],
    "conexiones": [
        {"origen": "A", "destino": "B", "minutos": 4, "bidireccional": True, "activa": True},
        {"origen": "A", "destino": "C", "minutos": 2, "bidireccional": True, "activa": True},
        {"origen": "C", "destino": "B", "minutos": 1, "bidireccional": True, "activa": True},
        {"origen": "B", "destino": "D", "minutos": 5, "bidireccional": True, "activa": True},
        {"origen": "C", "destino": "D", "minutos": 10, "bidireccional": True, "activa": True},
    ],
}

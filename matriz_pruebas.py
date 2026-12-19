""" 
matriz_pruebas.py 
Matriz de Pruebas con Escenarios Válidos, Inválidos y de Borde (Casablanca) 
"""

LIMITE_500 = "a" * 500
NFD_ENVIO = "¿Cu\u00e1nto tarda el envi\u0301o?"  # Tilde suelta NFD

MATRIZ = [
    {
        "id": "MP-01",
        "tipo": "valido",
        "escenario": "Consulta en mayúsculas con espacios sobrantes",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": " ¿CUAL ES EL PLAZO PARA DEVOLVER? "},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["casablanca"],
            "fuentes": ["LICEO-01"],
        },
        "cubre": ["RF-01", "RF-02", "CA-02"],
    },
    {
        "id": "MP-02",
        "tipo": "invalido",
        "escenario": "Cuerpo JSON sin el campo obligatorio pregunta",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {},
        },
        "esperado": {"estado": 422, "contiene": ["pregunta"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-03",
        "tipo": "borde",
        "escenario": "Pregunta de 501 caracteres (supera el límite de 500)",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "a" * 501},
        },
        "esperado": {"estado": 422, "contiene": ["500"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-04",
        "tipo": "borde",
        "escenario": "Consulta con tilde escrita como signo suelto NFD",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": NFD_ENVIO},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["casablanca"],
        },
        "cubre": ["RF-02", "CA-02"],
    },
    {
        "id": "MP-05",
        "tipo": "invalido",
        "escenario": "Pregunta compuesta únicamente por espacios en blanco",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": " "},
        },
        "esperado": {"estado": 422, "contiene": ["min_length"]},
        "cubre": ["RF-01"],
    },
]

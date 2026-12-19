""" rubrica_gate3.py 
---------------- 
Rúbrica del Gate 3: Criterios, pesos, umbral de aprobación y condiciones no compensables. 
"""

UMBRAL = 60

# 60 puntos equivalen a la nota 4,0 (60% de exigencia)
CRITERIOS = [
    {
        "id": "C1",
        "nombre": "Problema, requerimientos y arquitectura",
        "peso": 10,
        "fuentes": ["readme"],
    },
    {
        "id": "C2",
        "nombre": "Funcionamiento end-to-end",
        "peso": 25,
        "fuentes": ["frio", "servicio"],
    },
    {
        "id": "C3",
        "nombre": "Integración IA, orquestación y RAG",
        "peso": 15,
        "fuentes": ["pytest"],
    },
    {
        "id": "C4",
        "nombre": "Backend FastAPI y Docker",
        "peso": 15,
        "fuentes": ["servicio", "api_md"],
    },
    {
        "id": "C5",
        "nombre": "QA, pruebas y evaluación de calidad",
        "peso": 10,
        "fuentes": ["pytest"],
    },
    {
        "id": "C6",
        "nombre": "Seguridad, riesgos y trazabilidad",
        "peso": 10,
        "fuentes": ["secretos"],
    },
    {
        "id": "C7",
        "nombre": "Documentación técnica",
        "peso": 5,
        "fuentes": ["readme", "api_md"],
    },
    {
        "id": "C8",
        "nombre": "Demo y defensa técnica",
        "peso": 10,
        "fuentes": ["frio"],
    },
]

NO_COMPENSABLES = [
    {
        "id": "NC-1",
        "nombre": "La solución se ejecuta de punta a punta",
        "evaluador": "Que la prueba en frío y los endpoints respondan sin caídas.",
    },
    {"id": "NC-2",
     "nombre": "El servicio expone endpoints funcionales y validados",
     "evaluador": "Que GET / y POST /consultas respondan con código 200.",

     },
    {
        "id": "NC-3",
        "nombre": "Demo en vivo construida y ejecutable",
        "evaluador": "Verificación del contrato técnico y ejecuciones en frío.",
    },
    {
        "id": "NC-4",
        "nombre": "Sin credenciales ni datos reales en el repositorio ni en el corpus",
        "evaluador": "Que los datos del corpus sean simulados y no existan claves expuestas.",
    }
]

ENTREGABLES = [
    ("Código y solución", ["servicio/main.py", "api.py"]),
    ("README técnico", ["README.md"]),
    ("Documentación de API", ["docs/api.md"]),
    ("Pruebas y Verificación", ["probar_en_frio.py",
     "verificar_readme.py", "verificar_api_md.py"]),
]

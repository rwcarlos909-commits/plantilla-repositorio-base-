""" 
ejemplos_api.py 
--------------- 
Bloque 45 (Gate 3): Muestras vivas y ejemplos de peticiones reales para la API. 
Define los payloads de entrada y escenarios de prueba (éxito y errores) para 
la documentación técnica en docs/api.md. 
"""

EJEMPLOS_API = [
    {
        "endpoint": "GET ",
        "descripcion": "Verificación de estado de salud (Healthcheck) del servidor.",
        "peticion": None, "respuesta_esperada": {
            "status": "OK",
            "mensaje": "Asistente de Orientación Técnica Territorial activo"
        }, "codigo_exito": 200,
        "casos_error": [
            {
                "codigo": 500,
                "descripcion": "Error interno del servidor si falla el arranque.",
                "respuesta": {"detail": "Internal Server Error"}
            }
        ]
    },
    {
        "endpoint": "POST /consultas",
        "descripcion": "Consulta al copiloto RAG sobre oferta laboral y capacitaciones en Casablanca y la V Región.",
        "peticion": {
            "pregunta": "¿Qué cursos SENCE hay disponibles para jóvenes en Casablanca?"
        },
        "respuesta_esperada": {
            "respuesta": "En Casablanca existen capacitaciones SENCE orientadas a competencias laborales...",
            "fuentes": ["SENCE_Casablanca_2026.pdf"],
            "latencia_ms": 1250,
            "trace_id": "a1b2c3d4-e5f6-7890-1234-56789abcdef0"
        },
        "codigo_exito": 200,
        "casos_error": [
            {
                "codigo": 422,
                "descripcion": "Error de validación (cuerpo JSON inválido o pregunta vacía).",
                "respuesta": {
                    "detail": [
                        {
                            "loc": ["body", "pregunta"],
                            "msg": "field required",
                            "type": "value_error.missing"
                        }
                    ]
                }
            },
            {
                "codigo": 400,
                "descripcion": "Rechazo por inyección o riesgo de seguridad (Capa 1).",
                "respuesta": {"detail": "Consulta bloqueada por política de seguridad."
                              }
            }
        ]
    }
]

if __name__ == "__main__":
    print(
        f"✅ Ejemplos de API cargados correctamente: {len(EJEMPLOS_API)} endpoints documentados.")

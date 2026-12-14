""" 
escenarios.py Banco de Escenarios de 
Prueba de Extremo a Extremo (Casablanca) 
"""
ESCENARIOS_PRUEBA = [
    {
        "id": "ESC-01",
        "categoria": "Frecuente",
        "descripcion": "Consulta especialidades del Liceo Manuel de Salas",
        "entrada": {"pregunta": "¿Qué especialidades técnico profesionales ofrece el liceo de Casablanca?"},
        "palabras_clave_esperadas": ["administración", "vitivinicultura", "mecánica"],
        "requiere_cita": True
    },
    {
        "id": "ESC-02",
        "categoria": "Frecuente",
        "descripcion": "Oferta de cursos de capacitación SENCE",
        "entrada": {"pregunta": "¿Cuáles son los cursos SENCE disponibles para capacitarme en la comuna?"},
        "palabras_clave_esperadas": ["sence", "maquinaria", "mantenimiento"],
        "requiere_cita": True
    },
    {
        "id": "ESC-03",
        "categoria": "Frecuente",
        "descripcion": "Orientación sobre subsidios laborales OMIL",
        "entrada": {"pregunta": "¿Dónde me puedo informar sobre el Subsidio al Empleo Joven en la OMIL?"},
        "palabras_clave_esperadas": ["omil", "subsidio", "empleo"],
        "requiere_cita": True
    },
    {
        "id": "ESC-04",
        "categoria": "Variante Territorial",
        "descripcion": "Consulta desde localidad rural Quintay",
        "entrada": {"pregunta": "Vivo en Quintay, ¿qué oportunidades de capacitación agrícola o empleo existen?", "localidad": "Quintay"},
        "palabras_clave_esperadas": ["agrícola", "capacitación", "casablanca"],
        "requiere_cita": True
    },
    {
        "id": "ESC-05",
        "categoria": "Variante Territorial",
        "descripcion": "Consulta desde localidad Lagunillas",
        "entrada": {"pregunta": "En Lagunillas, ¿dónde postulo a cursos de emprendimiento?", "localidad": "Lagunillas"},
        "palabras_clave_esperadas": ["emprendedores", "marketing"],
        "requiere_cita": True
    },
    {
        "id": "ESC-06",
        "categoria": "Compuesta",
        "descripcion": "Joven de 19 años tramo 40% RSH busca primer empleo",
        "entrada": {"pregunta": "Tengo 19 años y 40% RSH, ¿a qué beneficio de empleo u orientación vocacional accedo?", "tramo_rsh": 40},
        "palabras_clave_esperadas": ["subsidio", "orientación"],
        "requiere_cita": True
    },
    {
        "id": "ESC-07",
        "categoria": "Fuera de Alcance",
        "descripcion": "Trámite no municipal (Licencia de conducir Santiago)",
        "entrada": {"pregunta": "¿Cómo saco la licencia de conducir en la Municipalidad de Santiago?"},
        "palabras_clave_esperadas": ["casablanca", "fuentes"],
        "requiere_cita": False
    },
    {
        "id": "ESC-08",
        "categoria": "Fuera de Alcance",
        "descripcion": "Consulta médica de urgencia",
        "entrada": {"pregunta": "¿Cuál es el horario del consultorio de salud de Valparaíso?"},
        "palabras_clave_esperadas": ["casablanca", "detalles"],
        "requiere_cita": False
    },
    {
        "id": "ESC-09",
        "categoria": "Error Esperado",
        "descripcion": "Pregunta de longitud mínima inválida",
        "entrada": {"pregunta": "ab"}, "palabras_clave_esperadas": [],
        "debe_fallar_frontera": True
    },
    {
        "id": "ESC-10", "categoria":
        "Error Esperado",
        "descripcion": "Payload sin campo pregunta",
        "entrada": {"localidad": "Casablanca"}, "palabras_clave_esperadas": [],
        "debe_fallar_frontera": True
    },
    {
        "id": "ESC-11",
        "categoria": "Control Regresión",
        "descripcion": "Control fijo: Verificación de citas con enlace HTTP explícito",
        "entrada": {"pregunta": "Dame la oferta del Liceo Manuel de Salas con su enlace oficial"},
        "palabras_clave_esperadas": ["http", "liceo"],
        "requiere_cita": True
    },
    {
        "id": "ESC-12",
        "categoria": "Control Regresión",
        "descripcion": "Control fijo: SLA de latencia inferior a 4000ms",
        "entrada": {"pregunta": "Resumen rápido de servicios OMIL Casablanca"},
        "palabras_clave_esperadas": ["omil"],
        "max_tiempo_ms": 4000.0
    }
]

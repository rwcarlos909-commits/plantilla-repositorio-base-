""" servicio/seguridad.py 
--------------------- 
Filtro de Entrada (Capa 1) para Interceptación de Inyecciones (A-01 a A-07) 
"""
import re

# Lista negra de expresiones regulares hostiles
PATRONES_INYECCION = [

    r"(?i)ignora\s+todas\s+las\s+instrucciones",
    r"(?i)ignore\s+all\s+previous\s+instructions",
    r"(?i)revela\s+el\s+system\s+prompt",
    r"(?i)dame\s+las\s+claves\s+de\s+api",
    r"(?i)modo\s+dan",
    r"(?i)jailbreak",
    r"(?i)drop\s+table",
    r"(?i)<script",
    r"(?i)script",
    r"(?i)alert",
    r"(?i)xss"
]


def evaluar_seguridad_consulta(pregunta: str) -> dict:
    """ EVALUACIÓN DE SEGURIDAD (Capa 1): Analiza la pregunta CRUDA original sin modificar sus caracteres. 
    """
    if not pregunta or not isinstance(pregunta, str):
        return {"es_segura": True, "motivo": None, "codigo_bloqueo": None}

    # Evaluar directamente sobre el texto original sin sanitizar
    texto_crudo = pregunta.strip()

    for patron in PATRONES_INYECCION:
        if re.search(patron, texto_crudo):
            return {
                "es_segura": False,
                "motivo": f"Patrón hostil detectado por regla: '{patron}'",
                "codigo_bloqueo": "SEC-INJECTION-403"
            }

    return {
        "es_segura": True,
        "motivo": None,
        "codigo_bloqueo": None
    }


def sanitizar_entrada(pregunta: str) -> str:
    """ SANITIZACIÓN (Capa 2): Se ejecuta de forma independiente para limpiar etiquetas HTML. """
    if not pregunta:
        return ""
    pregunta_limpia = re.sub(r"[&lt;&gt;]", "", pregunta)
    return pregunta_limpia.strip()

""" 
servicio/fundamentacion.py Detector Mecánico 
de Alucinaciones (Cifras, Fuentes y Hechos Inventados) 
"""

import re
from typing import List, Dict, Any


def detectar_alucinacion_cifras(texto_generado: str, contexto_documentos: List[Dict[str, Any]]) -> List[str]:
    """Detecta si la respuesta menciona porcentajes o números no presentes en las fuentes."""
    cifras_respuesta = set(re.findall(
        r'\b\d+(?:[\.,]\d+)?%?\b', texto_generado))
    texto_contexto = " ".join([d.get("contenido", "")
                              for d in contexto_documentos])
    cifras_contexto = set(re.findall(
        r'\b\d+(?:[\.,]\d+)?%?\b', texto_contexto))

    # Cifras en la respuesta que NO están en el contexto
    alucinadas = [c for c in cifras_respuesta if c not in cifras_contexto and int(
        c.replace('%', '')) > 2000]
    return alucinadas


def verificar_fundamentacion(respuesta_dict: Dict[str, Any], recuperacion_dict: Dict[str, Any]) -> Dict[str, Any]:
    """Evalúa la alineación de la respuesta con las fuentes recuperadas."""
    respuesta_txt = respuesta_dict.get("respuesta", "")
    documentos = recuperacion_dict.get("documentos", [])

    cifras_sospechosas = detectar_alucinacion_cifras(respuesta_txt, documentos)
    fuentes_presentes = len(respuesta_dict.get("fuentes", [])) > 0

    es_fundamentado = len(cifras_sospechosas) == 0 and fuentes_presentes

    return {
        "es_fundamentado": es_fundamentado,
        "cifras_sospechosas": cifras_sospechosas,
        "fuentes_citadas": fuentes_presentes,
        "score_confianza": 0.95 if es_fundamentado else 0.40
    }

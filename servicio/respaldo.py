"""
servicio/respaldo.py Modelo de Respaldo con el Mismo
Contrato Pydantic que el Componente Real
"""

import os
from servicio.contratos import RespuestaModeloRaw, PromptEnsamblado


class ModeloRespaldo:
    """
    Modelo de contingencia que se activa de forma transparente cuando el proveedor
    principal no está disponible o cuando PERMITIR_RESPALDO=1 está configurado
    en las variables de entorno.
    """

    def __init__(self):
        self.nombre_modelo = "respaldo-local-casablanca-v1"
        self.permitir_respaldo = (
            os.getenv("PERMITIR_RESPALDO", "1").lower() in ["1", "true"]
        )

    def generar(self, prompt_obj: PromptEnsamblado) -> RespuestaModeloRaw:
        if not self.permitir_respaldo:
            raise RuntimeError(
                "El servicio de respaldo está desactivado (PERMITIR_RESPALDO=0)."
            )

        texto_respaldo = (
            "[MODO RESPALDO ACTIVO] En respuesta a su consulta sobre Casablanca: "
            "Se entregan las fuentes oficiales locales de contingencia. "
            f"Detalles: {prompt_obj.usuario_prompt[:150]}..."
        )

        return RespuestaModeloRaw(
            texto_generado=texto_respaldo,
            modelo_utilizado=self.nombre_modelo,
            tokens_usados=45,
            es_respaldo=True,
        )


def obtener_estado_respaldo() -> dict:
    """
    Informa al endpoint /salud sobre la disponibilidad
    y estado del modelo de respaldo.
    """
    permitido = os.getenv("PERMITIR_RESPALDO", "1").lower() in ["1", "true"]
    return {
        "respaldo_permitido": permitido,
        "modelo_respaldo_activo": "respaldo-local-casablanca-v1" if permitido else None,
        "estado": "Sano con respaldo disponible" if permitido else "Sin respaldo (requiere API principal)",
    }

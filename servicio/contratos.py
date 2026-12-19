"""
servicio/contratos.py 
Guardias de Contrato en la Frontera (Pydantic v2) Garantizan que la información que 
fluye entre componentes cumple con los esquemas acordados. 
"""

from typing import List, Optional
from pydantic import BaseModel, Field, field_validator


class EntradaConsulta(BaseModel):
    pregunta: str = Field(
        ...,
        min_length=3,
        max_length=500,
        description="Consulta en lenguaje natural del usuario"
    )
    localidad: Optional[str] = Field(
        default="Casablanca Centro",
        description="Localidad de origen para priorización",
    )
    tramo_rsh: Optional[int] = Field(
        default=None, ge=0, le=100, description="Tramo del Registro Social de Hogares"
    )

    @field_validator('pregunta', mode='before')
    @classmethod
    def validar_no_espacio_vacios(cls, v: str) -> str:
        if isinstance(v, str):
            v_limpia = v.strip()
            if len(v_limpia) < 3:
                raise ValueError(
                    "min_length: La pregunta debe tener al menos 3 caracteres no vacíos.")
            return v_limpia
        return v


class DocumentoRecuperado(BaseModel):

    id_fuente: str
    titulo: str
    contenido: str
    score: float = Field(ge=0.0, le=1.0)
    enlace: Optional[str] = None
    es_local: bool = True


class ResultadoRecuperacion(BaseModel):

    pregunta: str
    documentos: List[DocumentoRecuperado]
    total_hallados: int


class PromptEnsamblado(BaseModel):
    sistema_prompt: str
    usuario_prompt: str
    metadatos_contexto: dict


class RespuestaModeloRaw(BaseModel):
    texto_generado: str
    modelo_utilizado: str
    tokens_usados: int = 0
    es_respaldo: bool = False


class RespuestaFinalEmbalada(BaseModel):
    respuesta: str
    fuentes: List[dict]
    tiempo_procesamiento_ms: float
    es_respaldo: bool = False
    trace_id: Optional[str] = None

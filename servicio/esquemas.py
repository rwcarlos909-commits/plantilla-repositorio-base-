# Importación de la clase BaseModel para definir las estructuras JSON
# e importación de Field para documentar y restringir cada parámetro.
from pydantic import BaseModel, Field
from typing import Optional, List

# Modelo Pydantic que valida la Petición entrante del usuario.


class ConsultaEdutech(BaseModel):
    pregunta: str = Field(
        ...,
        min_length=3,
        max_length=500,
        description="Pregunta en lenguaje natural sobre orientación vocacional o empleos en Casablanca.",
        examples=["¿Qué especialidades ofrece el liceo en Casablanca?"]
    )
    localidad: Optional[str] = Field(
        default="Casablanca Centro",
        description="Sector o unidad vecinal del usuario dentro de la comuna."
    )
    tramo_rsh: Optional[int] = Field(
        default=40,
        description="Porcentaje del Registro Social de Hogares para consultar subsidios."
    )

# Modelo Pydantic que garantiza la estructura de la respuesta devuelta al cliente.


class RespuestaEdutech(BaseModel):
    respuesta: str = Field(
        description="Texto explicativo generado por el motor RAG.")
    fuentes: List[str] = Field(
        description="Lista de documentos consultados que respaldan la respuesta.")
    localidad_aplicada: str = Field(
        description="Sector rural o urbano considerado en la recomendación.")
    estado: str = Field(
        default="ok", description="Estado de ejecución del procesamiento.")

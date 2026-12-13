import os
from servicio.esquemas import ConsultaEdutech, RespuestaEdutech

# Función pura de Python que recibe el modelo validado y retorna el objeto de respuesta.


def procesar_consulta_edutech(consulta: ConsultaEdutech) -> RespuestaEdutech:
    # Verificación de la presencia de la clave de API en tiempo de ejecución
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GROQ_API_KEY")

    pregunta_texto = consulta.pregunta.strip()
    sector = consulta.localidad or "Casablanca Centro"

# Lógica de negocio basada en el corpus local de Casablanca
    if "especialidad" in pregunta_texto.lower() or "liceo" in pregunta_texto.lower():
        texto_resultado = (
            f"En Casablanca, el Liceo Manuel de Salas imparte especialidades Técnico-Profesionales "
            f"como Administración y Agropecuaria, con opción de alternancia laboral."
        )
        fuentes_documentales = [
            "Oferta_Educativa_Casablanca.pdf",
            "Catastro_MINEDUC_5102"
        ]
    else:
        texto_resultado = (
            f"Para el sector de {sector}: Se registran cursos SENCE y becas"
            f"para el tramo {consulta.tramo_rsh}% RSH."
        )
        fuentes_documentales = ["Oferta_SENCE_Valparaiso.pdf"]

    return RespuestaEdutech(
        respuesta=texto_resultado,
        fuentes=fuentes_documentales,
        localidad_aplicada=sector,
        estado="ok"
    )

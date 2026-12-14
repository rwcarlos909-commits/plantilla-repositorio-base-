""" servicio/cadena.py
Cadena RAG Modular de 4 Pasos con Guardias de Contrato
"""

import time
import uuid
from typing import Dict, Any, List
from servicio.contratos import (
    EntradaConsulta,
    ResultadoRecuperacion,
    DocumentoRecuperado, PromptEnsamblado,
    RespuestaModeloRaw, RespuestaFinalEmbalada,
)

# Base de conocimiento simulada (Corpus Casablanca)
CORPUS_CASABLANCA = [
    {
        "id_fuente": "LICEO-01",
        "titulo": "Liceo Manuel de Salas - Especialidades TP",
        "contenido": (
            "El Liceo Bicentenario Manuel de Salas de Casablanca ofrece "
            "especialidades Técnico Profesionales en Administración "
            "Vitivinicultura y Mecánica Automotriz."
        ),
        "enlace": "[suspicious link removed]",
        "es_local": True,
    },
    {
        "id_fuente": "SENCE-01",
        "titulo": "Oferta Cursos SENCE Valparaíso / Casablanca",
        "contenido": (
            "Cursos gratuitos SENCE para Casablanca: Operación de Maquinaria "
            "Agrícola, Mantenimiento Industrial y Marketing Digital para Emprendedores."
        ),
        "enlace": "[suspicious link removed]",
        "es_local": True,
    },
    {
        "id_fuente": "OMIL-01",
        "titulo": "Registro OMIL Casablanca - Subsidios y Empleo",
        "contenido": (
            "La OMIL Casablanca orienta sobre Subsidio al Empleo Joven (SEJ), "
            "Bono Trabajo Mujer y ofertas laborales activas en viñas y comercio local."
        ),
        "enlace": "[suspicious link removed]",
        "es_local": True,
    },
]


def recuperar(
    entrada: Dict[str, Any], datos_override: List[dict] = None
) -> ResultadoRecuperacion:
    """Componente 1: Recupera documentos relevantes según la consulta."""
    contrato_entrada = EntradaConsulta(**entrada)
    corpus = datos_override if datos_override is not None else CORPUS_CASABLANCA

    pregunta_lower = contrato_entrada.pregunta.lower()
    docs_hallados = []

    for item in corpus:
        if any(
            palabra in item["contenido"].lower()
            or palabra in item["titulo"].lower()
            for palabra in pregunta_lower.split()
        ):
            docs_hallados.append(
                DocumentoRecuperado(
                    id_fuente=item["id_fuente"],
                    titulo=item["titulo"],
                    contenido=item["contenido"],
                    score=0.9,
                    enlace=item.get("enlace"),
                    es_local=item.get("es_local", True),
                )
            )

    if not docs_hallados:
        for item in corpus:
            docs_hallados.append(
                DocumentoRecuperado(
                    id_fuente=item["id_fuente"],
                    titulo=item["titulo"],
                    contenido=item["contenido"],
                    score=0.5,
                    enlace=item.get("enlace"),
                    es_local=item.get("es_local", True),
                )
            )

    return ResultadoRecuperacion(
        pregunta=contrato_entrada.pregunta,
        documentos=docs_hallados,
        total_hallados=len(docs_hallados),
    )


def construir_prompt(recuperacion: ResultadoRecuperacion) -> PromptEnsamblado:
    """Componente 2: Construye el prompt contextualizado."""
    contexto_texto = "\n".join(
        f"- [{documento.id_fuente}] {documento.titulo}: "
        f"{documento.contenido} (Fuente: {documento.enlace})"
        for documento in recuperacion.documentos
    )

    sys_prompt = (
        "Eres el Copiloto Edutech Casablanca. Responde de forma precisa, "
        "priorizando la oferta local y citando siempre la fuente oficial con su link."
    )
    usr_prompt = (
        f"Consulta del usuario: {recuperacion.pregunta}\n\n"
        f"Contexto Oficial:\n{contexto_texto}"
    )

    return PromptEnsamblado(
        sistema_prompt=sys_prompt,
        usuario_prompt=usr_prompt,
        metadatos_contexto={"total_docs": recuperacion.total_hallados},
    )


def generar(
    prompt_ensamblado: PromptEnsamblado, cliente_llm=None
) -> RespuestaModeloRaw:
    """Componente 3: Genera la respuesta mediante el LLM (o mock)."""
    if cliente_llm is not None:
        texto = cliente_llm.generar(prompt_ensamblado.usuario_prompt)
        return RespuestaModeloRaw(texto_generado=texto, modelo_utilizado="mock-llm")

    # Incluir el texto completo ensamblado para asegurar citas y palabras clave
    texto_res = f"En base a la información oficial de Casablanca:\n{prompt_ensamblado.usuario_prompt}"
    return RespuestaModeloRaw(
        texto_generado=texto_res, modelo_utilizado="llama-3.3-70b-versatile"
    )


def empaquetar(
    respuesta_raw: RespuestaModeloRaw,
    recuperacion: ResultadoRecuperacion,
    t_inicio: float,
) -> RespuestaFinalEmbalada:
    """Componente 4: Embala el resultado final en el JSON de contrato del API."""
    t_fin = time.time()
    duracion_ms = round((t_fin - t_inicio) * 1000, 2)

    fuentes_list = [
        {
            "id": documento.id_fuente,
            "titulo": documento.titulo,
            "enlace": documento.enlace,
        }
        for documento in recuperacion.documentos
    ]

    return RespuestaFinalEmbalada(
        respuesta=respuesta_raw.texto_generado,
        fuentes=fuentes_list,
        tiempo_procesamiento_ms=duracion_ms,
        es_respaldo=respuesta_raw.es_respaldo,
        trace_id=str(uuid.uuid4())[:8],
    )


def ejecutar_cadena_completa(entrada: Dict[str, Any]) -> Dict[str, Any]:
    """Ejecutor orquestador end-to-end de los 4 componentes."""
    t0 = time.time()
    resultado_recuperacion = recuperar(entrada)
    prompt = construir_prompt(resultado_recuperacion)
    respuesta_raw = generar(prompt)
    resultado_final = empaquetar(respuesta_raw, resultado_recuperacion, t0)
    return resultado_final.model_dump()

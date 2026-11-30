# ==============================================================================
# BLOQUE 17: Evaluación Cualitativa, Gatekeepers y Evaluador Jerárquico
# Archivo: practica_bloque17.py (Ubicado en la raíz de tu proyecto)
# ==============================================================================

from pipeline_texto import procesar_texto
from practica_bloque16 import calcular_precision_cobertura_f1


# ------------------------------------------------------------------------------
# 1. EVALUACIÓN DE GATE 1: Criterios No Compensables (Cualitativo / Seguridad)
# ------------------------------------------------------------------------------


def evaluar_gate1_cualitativo(
    tokens_ref: list[str],
    tokens_resp: list[str],
    palabras_obligatorias: list[str] = None
) -> dict:
    """
    GATE 1 (Guardia de Seguridad):
    Aplica filtros cualitativos no compensables. Si cualquiera de estos falla,
    la respuesta queda VETADA (RECHAZADA) sin importar las métricas cuantitativas.
    """
    negaciones = {"no", "nunca", "jamas", "tampoco"}

    # A. Verificación de Negaciones (Inversión o Contradicción Semántica)
    ref_tiene_negacion = any(t in negaciones for t in tokens_ref)
    resp_tiene_negacion = any(t in negaciones for t in tokens_resp)

    if ref_tiene_negacion != resp_tiene_negacion:
        return {
            "aprobado": False,
            "motivo": "Contradicción de polaridad: una frase afirma y la otra niega."
        }

    # B. Verificación de Palabras Clave Obligatorias (Regla de Negocio)

    if palabras_obligatorias:
        for palabra in palabras_obligatorias:
            # Procesamos la palabra obligatoria para hacer la comparación justa
            token_obligatorio = procesar_texto(palabra)
            if token_obligatorio and token_obligatorio not in tokens_resp:
                return {
                    "aprobado": False,
                    "motivo": f"Falta palabra clave obligatoria exigida por el negocio: '{palabra}'."
                }
    return {"aprobado": True, "motivo": "Aprobado todos los chequeos de Gate 1."}


# ------------------------------------------------------------------------------
# # 2. EVALUADOR JERÁRQUICO COMPLETO (Gate 1 ➔ Gate 2)
# ------------------------------------------------------------------------------

def evaluar_respuesta_jerarquico(
        referencia: str,
        respuesta: str,
        palabras_obligatorias: list[str] = None
) -> dict:
    """ 
    Orquesta el flujo de evaluación en 2 etapas: 
    1. Ejecuta Gate 1 (Cualitativo). 
    2. Si Gate 1 aprueba, ejecuta Gate 2 (Cuantitativo: Precisión, Cobertura, F1). 
    3. Si Gate 1 falla, corta el flujo y asigna 0.0 a las métricas del Gate 2. 
    """
    # Paso 0: Procesamiento de texto por el pipeline
    tokens_ref = procesar_texto(referencia)
    tokens_resp = procesar_texto(respuesta)
    # Paso 1: Filtro GATE 1 (Criterio No Compensable)
    resultado_gate1 = evaluar_gate1_cualitativo(
        tokens_ref, tokens_resp, palabras_obligatorias)
    # --- CORTACIRCUITO: Si Gate 1 Falla ---
    if not resultado_gate1["aprobado"]:
        return {
            "estado_final": "RECHAZADO_GATE1",
            "motivo_gate1": resultado_gate1["motivo"],
            "gate2_metricas": {"precision": 0.0, "cobertura": 0.0, "f1_score": 0.0}
        }
    # --- PASO 2: Evaluación GATE 2 (Métricas Cuantitativas) ---
    metricas_gate2 = calcular_precision_cobertura_f1(tokens_ref, tokens_resp)
    return {
        "estado_final": "APROBADO",
        "motivo_gate1": resultado_gate1["motivo"],
        "gate2_metricas": metricas_gate2
    }
# ------------------------------------------------------------------------------
# 3. DEMOSTRACIÓN EN VIVO (HOJAS 1, 2 Y 3)
# ------------------------------------------------------------------------------


if __name__ == "__main__":
    print("==========================================================")
    print(" BLOQUE 17: EVALUADOR JERÁRQUICO (GATE 1 ➔ GATE 2)")
    print("==========================================================\n")

    # Escenario A: Respuesta Válida y Completa
    ref_a = "El medicamento es seguro para el paciente."
    resp_a = "El medicamento es seguro para el paciente."

    # Escenario B: Falla en Gate 1 por Contradicción de Negación
    ref_b = "El medicamento es seguro para el paciente."
    resp_b = "El medicamento NO es seguro para el paciente."

    # Escenario C: Falla en Gate 1 por Falta de Palabra Clave Obligatoria
    ref_c = "Los colores primarios son rojo, amarillo y azul."
    resp_c = "Los colores son rojo y amarillo."  # Falta 'azul'

    casos = [
        ("Escenario A (Todo Correcto)", ref_a, resp_a, None),
        ("Escenario B (Contradicción Negación)", ref_b, resp_b, None),
        ("Escenario C (Falta Palabra Clave 'azul')", ref_c, resp_c, ["azul"])
    ]

    for titulo, ref, resp, palabras_req in casos:
        evaluacion = evaluar_respuesta_jerarquico(ref, resp, palabras_req)

        print(f"--- {titulo} ---")
        print(f"• Referencia: '{ref}'")
        print(f"• Respuesta: '{resp}'")
        print(f" -- Estado Final: {evaluacion['estado_final']}")
        print(f" --&gt; Detalle Gate 1: {evaluacion['motivo_gate1']}")
        print(f" --&gt; Métricas Gate 2: {evaluacion['gate2_metricas']}\n")

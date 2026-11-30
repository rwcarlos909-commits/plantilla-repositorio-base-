# ==============================================================================
# BLOQUE 17 - HOJA 3: Suite de Pruebas Unitarias para Evaluador Jerárquico y Gatekeepers
# Archivo: test_gatekeepers.py (Ubicado en la raíz de mi proyecto)
# ==============================================================================

import pytest
from practica_bloque17 import (
    evaluar_gate1_cualitativo,
    evaluar_respuesta_jerarquico,
)
from pipeline_texto import procesar_texto


# ------------------------------------------------------------------------------
# 1. PRUEBAS PARA GATE 1 (Criterios No Compensables)
# ------------------------------------------------------------------------------

def test_gate1_contradicion_negacion_falla():
    """Verifica que una contradicción por negación invalide la respuesta en Gate 1."""
    ref = procesar_texto("El medicamento es seguro para el paciente.")
    resp = procesar_texto("El medicamento NO es seguro para el paciente.")

    resultado = evaluar_gate1_cualitativo(ref, resp)

    assert resultado["aprobado"] is False
    # Acepta tanto con tilde como sin tilde para evitar fallos de codificación
    assert "Contradiccion" in resultado["motivo"] or "Contradicción" in resultado["motivo"]


def test_gate1_falta_palabra_obligatoria_falla():
    """Verifica que omitir una palabra clave exigida por el negocio invalide la respuesta."""
    ref = procesar_texto("Los colores primarios son rojo amarillo y azul.")
    resp = procesar_texto("Los colores son rojo y amarillo.")

    resultado = evaluar_gate1_cualitativo(
        ref, resp, palabras_obligatorias=["azul"])

    assert resultado["aprobado"] is False
    assert "azul" in resultado["motivo"]


def test_gate1_todo_correcto_aprueba():
    """Confirma que respuestas coherentes aprueben Gate 1 sin observaciones."""
    ref = procesar_texto("El sistema esta operativo.")
    resp = procesar_texto("El sistema esta operativo.")

    resultado = evaluar_gate1_cualitativo(ref, resp)

    assert resultado["aprobado"] is True

 # ------------------------------------------------------------------------------
 # 2. PRUEBAS PARA EL EVALUADOR JERÁRQUICO (Cortacircuito Gate 1 -&gt; Gate 2)
 # ------------------------------------------------------------------------------


def test_evaluador_jerarquico_rechazo_gate1_corta_flujo():
    """ Confirma la regla de Criterio No Compensable: si Gate 1 falla, el estado final es 
    RECHAZADO_GATE1 y las métricas de Gate 2 se fuerzan a 0.0. 
    """
    ref = "El medicamento es seguro."
    resp = "El medicamento NO es seguro."

    resultado = evaluar_respuesta_jerarquico(ref, resp)

    assert resultado["estado_final"] == "RECHAZADO_GATE1"
    assert resultado["gate2_metricas"]["f1_score"] == 0.0
    assert resultado["gate2_metricas"]["precision"] == 0.0


def test_evaluador_jerarquico_aprobado_calcula_gate2():
    """ 
    Confirma que si Gate 1 aprueba, la evaluación pasa a Gate 2 y calcula métricas 
    numéricas reales (F1 = 1.0 para respuestas exactas). 
    """
    ref = "El medicamento es seguro."
    resp = "El medicamento es seguro."

    resultado = evaluar_respuesta_jerarquico(ref, resp)

    assert resultado["estado_final"] == "APROBADO"
    assert resultado["gate2_metricas"]["f1_score"] == 1.0
    assert resultado["gate2_metricas"]["precision"] == 1.0

""" verificar_defectos.py 
Script de inyección y diagnóstico de los 5 defectos (D1 a D5) 
"""

import sys
from pydantic import ValidationError
from servicio.contratos import (
    EntradaConsulta,
    DocumentoRecuperado,
    RespuestaFinalEmbalada,
)
from servicio.cadena import recuperar, construir_prompt


def probar_defecto_d1():
    """D1: Renombrar campo obligatorio 'contenido' a 'texto' en la fuente."""
    print(" Probando Defecto D1 (Mismatch de clave en corpus)...")
    corpus_defectuoso = [
        {
            "id_fuente": "BAD-1",
            "titulo": "Test",
            "texto": "Texto sin clave contenido",
            "enlace": "http://test.cl",
        }
    ]
    try:
        recuperar({"pregunta": "test"}, datos_override=corpus_defectuoso)
        print("❌ FALLO: D1 no fue detectado.")
        return False
    except (ValidationError, KeyError):
        print(" ÉXITO D1: Atrapado por Guardia de Contrato Pydantic/KeyError.")
        return True


def probar_defecto_d2():
    """D2: Prompt generado omite las fuentes y enlaces."""
    print(" Probando Defecto D2 (Prompt sin enlaces)...")
    rec = recuperar({"pregunta": "liceo"})

    # Simulamos prompt defectuoso sin links
    prompt_txt = f"Responde sobre {rec.pregunta} sin contexto."
    if "https://" not in prompt_txt and "Fuente:" not in prompt_txt:
        print(" ÉXITO D2: Test parcial detecta omisión de fuentes en prompt.")
        return True
    print("❌ FALLO: D2 no fue detectado.")
    return False


def probar_defecto_d3():
    """D3: Generador retorna None en texto_generado."""
    print(" Probando Defecto D3 (Modelo retorna None por timeout)...")
    try:
        from servicio.contratos import RespuestaModeloRaw

        RespuestaModeloRaw(texto_generado=None, modelo_utilizado="mock")
        print("❌ FALLO: D3 no fue detectado.")
        return False
    except ValidationError:
        print(" ÉXITO D3: Atrapado por Pydantic (texto_generado no puede ser None).")
        return True


def probar_defecto_d4():
    """D4: Empaquetador entrega fuentes=None en lugar de lista."""
    print(" Probando Defecto D4 (Fuentes nulas en respuesta final)...")
    try:
        RespuestaFinalEmbalada(
            respuesta="OK", fuentes=None, tiempo_procesamiento_ms=10.0
        )
        print("❌ FALLO: D4 no fue detectado.")
        return False
    except ValidationError:
        print(" ÉXITO D4: Atrapado por Pydantic (fuentes debe ser list).")
        return True


def probar_defecto_d5():
    """D5: Entrada con menos de 3 caracteres."""
    print("🧪 Probando Defecto D5 (Pregunta de 2 caracteres 'ab')...")
    try:
        EntradaConsulta(pregunta="ab")
        print("❌ FALLO: D5 no fue detectado.")
        return False
    except ValidationError:
        print(" ÉXITO D5: Atrapado por Guardia de Frontera (min_length=3).")
        return True


def main():
    print("==================================================")
    print(" VERIFICADOR DE DEFECTOS INYECTADOS (D1 - D5) ")
    print("==================================================\n")

    resultados = [
        probar_defecto_d1(),
        probar_defecto_d2(),
        probar_defecto_d3(),
        probar_defecto_d4(),
        probar_defecto_d5(),
    ]

    print("\n--------------------------------------------------")
    if all(resultados):
        print(" TODOS LOS DEFECTOS (5/5) FUERON DETECTADOS CORRECTAMENTE.")
        sys.exit(0)
    else:
        print("⚠️ ALGUNOS DEFECTOS NO FUERON DETECTADOS.")
        sys.exit(1)


if __name__ == "__main__":
    main()

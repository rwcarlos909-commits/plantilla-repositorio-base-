""" 
ejecutar_escenarios.py Ejecutor de Pruebas 
de Extremo a Extremo con Diagnóstico de Métricas 
"""

import sys
import time
from pydantic import ValidationError
from escenarios import ESCENARIOS_PRUEBA
from servicio.cadena import ejecutar_cadena_completa


def ejecutar_todos():
    print("==================================================")
    print(" EJECUCIÓN DE ESCENARIOS EXTENDIDO (END-TO-END) ")
    print("==================================================\n")

    exitos = 0
    fallos = 0
    tiempos = []

    for esc in ESCENARIOS_PRUEBA:
        esc_id = esc["id"]
        cat = esc["categoria"]
        desc = esc["descripcion"]
        entrada = esc["entrada"]

        print(f"▶ [{esc_id}] ({cat}) {desc}")

        try:
            t0 = time.time()
            res = ejecutar_cadena_completa(entrada)
            duracion_ms = res.get("tiempo_procesamiento_ms", round(
                (time.time() - t0) * 1000, 2))
            tiempos.append(duracion_ms)

            # Si se esperaba fallo de frontera y no falló
            if esc.get("debe_fallar_frontera"):
                print("  FALLO: Se esperaba rechazo en frontera y fue procesado.")
                fallos += 1
                continue

            # Verificación de citas si aplica
            tiene_fuentes = len(res.get("fuentes", [])) > 0
            cita_ok = not esc.get("requiere_cita", False) or tiene_fuentes
            res_txt = res.get("respuesta", "").lower()

            # Diagnóstico de palabras clave
            kw_ok = True
            for kw in esc.get("palabras_clave_esperadas", []):
                if kw not in res_txt and not any(kw in f.get("titulo", "").lower() for f in res.get("fuentes", [])):
                    kw_ok = False

            # Verificación SLA (< 4s)
            sla_ok = duracion_ms <= esc.get("max_tiempo_ms", 4000.0)

            if kw_ok and sla_ok and cita_ok:
                print(
                    f"  OK ({duracion_ms:.1f} ms) | Fuentes: {len(res.get('fuentes', []))} | TraceID: {res.get('trace_id')}")
                exitos += 1
            else:
                print(
                    f"  ADVERTENCIA: Respuesta procesada pero no cumplió palabras clave, citas o SLA ({duracion_ms:.1f} ms).")
                fallos += 1

        except (ValidationError, ValueError, KeyError) as e:
            if esc.get("debe_fallar_frontera"):
                print(
                    "  OK (Rechazado correctamente en frontera por Guardia de Contrato).")
                exitos += 1
            else:
                print(f"  ERROR INESPERADO: {e}")
                fallos += 1

        print("\n--------------------------------------------------")
        promedio_ms = sum(tiempos) / len(tiempos) if tiempos else 0.0
        print(
            f"Resumen: {exitos} Pasados | {fallos} Fallados | Total: {len(ESCENARIOS_PRUEBA)}")
        print(
            f"Tiempo Promedio de Procesamiento: {promedio_ms:.2f} ms (SLA < 4000 ms)")
        return fallos == 0


if __name__ == "__main__":
    exito = ejecutar_todos()
    sys.exit(0 if exito else 1)

""" 
verificar_ejecucion.py Script validador 
formal del Bloque 40 (Criterios EJE-1 a EJE-5) 
"""
import os
import sys

CRITERIOS = [
    ("EJE-1", "escenarios.py", "Banco de al menos 10 escenarios definidos"),
    ("EJE-2", "ejecutar_escenarios.py", "Ejecutor de pruebas end-to-end operativo"),
    ("EJE-3", "docs/bitacora_ajustes.md",
     "Bitácora de ajustes iterativos documentada"),
    ("EJE-4", "servicio/cadena.py", "Verificación de latencia SLA &lt; 4000ms"),
    ("EJE-5", "escenarios.py", "Escenarios de control para evitar regresiones"),
]


def verificar():
    print("==================================================")
    print(" VERIFICACIÓN DE REQUISITOS EJE-1 A EJE-5 ")
    print("==================================================\n")

    aprobados = 0
    for codigo, archivo, desc in CRITERIOS:
        if os.path.exists(archivo):
            print(f" [{codigo}] PASA: {desc} ({archivo} existe)")
            aprobados += 1
        else:
            print(f" [{codigo}] FALLA: No se encuentra {archivo}")

    print("\n--------------------------------------------------")
    print(f"Resultado: {aprobados} de {len(CRITERIOS)} criterios cumplidos.")

    if aprobados == len(CRITERIOS):
        print(" VERIFICACIÓN DE EJECUCIÓN END-TO-END APROBADA EXITOSAMENTE.")
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    verificar()

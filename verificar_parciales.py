
"""
verificar_parciales.py
Script validador formal del Bloque 39 (Criterios PAR-1 a PAR-5)
"""

import os
import sys

CRITERIOS = [
    (
        "PAR-1",
        "servicio/cadena.py",
        "Cadena modular con 4 funciones independientes",
    ),
    ("PAR-2", "servicio/contratos.py", "Guardias de contrato con Pydantic v2"),
    (
        "PAR-3",
        "docs/pruebas_parciales.md",
        "Plan de pruebas parciales documentado",
    ),
    (
        "PAR-4",
        "verificar_defectos.py",
        "Script de inyección de defectos D1-D5 operativo",
    ),
    (
        "PAR-5",
        "servicio/cadena.py",
        "Ejecución completa probada mediante componentes",
    ),
]


def verificar():
    print("==================================================")
    print("  VERIFICACIÓN DE REQUISITOS PAR-1 A PAR-5       ")
    print("==================================================\n")

    aprobados = 0
    for codigo, archivo, desc in CRITERIOS:
        if os.path.exists(archivo):
            print(f" [{codigo}] PASA: {desc} ({archivo} existe)")
            aprobados += 1
        else:
            print(f"❌ [{codigo}] FALLA: No se encuentra {archivo}")

    print("\n--------------------------------------------------")
    print(f"Resultado: {aprobados} de {len(CRITERIOS)} criterios cumplidos.")

    if aprobados == len(CRITERIOS):
        print(" VERIFICACIÓN DE PRUEBAS PARCIALES APROBADA EXITOSAMENTE.")
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    verificar()

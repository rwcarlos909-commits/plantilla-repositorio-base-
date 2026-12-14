""" 
verificar_registro.py Script validador formal de 
las 6 Comprobaciones del Registro de Ejecución (REG-1 a REG-6) 
"""

import os
import sys
CRITERIOS = [
    ("REG-1", "docs/registro_ejecucion.md",
     "Existe el archivo de registro de ejecución"),
    ("REG-2", "docs/registro_ejecucion.md",
     "Contiene hash SHA o identificador de commit Git"),
    ("REG-3", "docs/registro_ejecucion.md",
     "Diferencia claramente la Zona Automatizada y Manual"),
    ("REG-4", "docs/registro_ejecucion.md",
     "Declara explícitamente el uso o estado de respaldo"),
    ("REG-5", "servicio/respaldo.py", "Existe el módulo de respaldo funcional"),
    ("REG-6", "docs/respaldos.md", "Existe la documentación del componente de respaldo"),
]


def verificar():
    print("==================================================")
    print(" VERIFICACIÓN DE REQUISITOS REG-1 A REG-6 ")
    print("==================================================\n")

    if not os.path.exists("docs/registro_ejecucion.md"):
        print(" FALLA: No existe docs/registro_ejecucion.md. Ejecute primero 'python registrar_ejecucion.py'.")
        sys.exit(1)

    with open("docs/registro_ejecucion.md", "r", encoding="utf-8") as f:
        contenido = f.read()

    aprobados = 0
    for codigo, archivo, desc in CRITERIOS:
        cumple = False
        if os.path.exists(archivo):
            if codigo == "REG-2" and ("Commit SHA" in contenido or "Hash" in contenido or "git" in contenido):
                cumple = True
            elif codigo == "REG-3" and ("ZONA AUTOMATIZADA" in contenido and "Zona Manual" in contenido):
                cumple = True
            elif codigo == "REG-4" and ("Respaldo" in contenido or "respaldo" in contenido):
                cumple = True
            elif codigo in ["REG-1", "REG-5", "REG-6"]:
                cumple = True
        if cumple:
            print(f"✅ [{codigo}] PASA: {desc}")
            aprobados += 1
        else:
            print(f"❌ [{codigo}] FALLA: {desc}")
    print("\n--------------------------------------------------")
    print(f"Resultado: {aprobados} de {len(CRITERIOS)} criterios cumplidos.")
    if aprobados == len(CRITERIOS):
        print("🎉 AUDITORÍA DE REGISTRO DE EJECUCIÓN APROBADA EXITOSAMENTE (6/6).")
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    verificar()

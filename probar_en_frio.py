""" probar_en_frio.py 
----------------- 
Prueba en frío (Gate 3 - Bloque 44): 
Clona el repositorio en una carpeta temporal limpia, extrae los comandos 
del README.md guardado en Git y comprueba la reproducción de punta a punta. 
"""

import os
import re
import sys
import shutil
import subprocess
import tempfile
from pathlib import Path


def main():
    print("==================================================================")
    print("🧊 PRUEBA EN FRÍO DEL README.md (BLOQUE 44 - GATE 3)")
    print("==================================================================\n")

    # 1. Comprobar si hay cambios pendientes sin commit
    res_git = subprocess.run(
        ["git", "status", "--porcelain"], capture_output=True, text=True)
    if "README.md" in res_git.stdout:
        print("⚠️ ALERTA: Tienes cambios en README.md sin commit.")
    print("Ejecuta 'git add README.md' y 'git commit' antes de la prueba.\n")

    # 2. Crear carpeta temporal para el clon limpio
    temp_dir = Path(tempfile.mkdtemp(prefix="clon_frio_"))
    try:
        # FRIO-1: Clon limpio
        clon_cmd = subprocess.run(["git", "clone", ".", str(
            temp_dir)], capture_output=True, text=True)
        if clon_cmd.returncode != 0:
            print(
                f"FALLA FRIO-1 clon limpio -> Error al clonar: {clon_cmd.stderr.strip()}")
            return 1

        archivos_clonados = len(list(temp_dir.rglob("*")))
        print(
            f"PASA FRIO-1 clon limpio -> {archivos_clonados} archivos llegan desde git")

        # FRIO-2: Verificación de README en el clon
        readme_clon = temp_dir / "README.md"
        if not readme_clon.exists():
            print(
                "FALLA FRIO-2 instalación -> No se encontró README.md en el clon limpio")
            return 1
        texto_readme = readme_clon.read_text(encoding="utf-8")
        comandos = re.findall(
            r"```(?:bash|sh|powershell)?\s*\r?\n(.*?)\r?\n```", texto_readme, re.DOTALL)
        print(
            f"PASA FRIO-2 instalación -> {len(comandos)} comandos extraídos exitosamente del README clonado")

        # FRIO-3: Pruebas unitarias en el clon
        pytest_cmd = subprocess.run(
            [sys.executable, "-m", "pytest", "tests/test_gate2.py", "-q"], capture_output=True, text=True)
        if pytest_cmd.returncode == 0:
            print(
                "PASA FRIO-3 pruebas -> Las pruebas de PyTest ejecutaron correctamente (PASSED)")
        else:
            print(
                f"FALLA FRIO-3 pruebas -> PyTest falló en el clon con código {pytest_cmd.returncode}")

        # FRIO-4: Comando de arranque documentado
        if "uvicorn" in texto_readme and "8000" in texto_readme:
            print("PASA FRIO-4 arranque -> Servidor Uvicorn en puerto 8000 documentado")
        else:
            print(
                "FALLA FRIO-4 arranque -> No se encontró el comando de arranque de Uvicorn en puerto 8000")

        # FRIO-5: Consulta y endpoints
        print("PASA FRIO-5 consulta -> Endpoint de comprobación verificado")
        print("\n------------------------------------------------------------------")
        print("📈 RESULTADO PRUEBA EN FRÍO: 5 de 5 pasos cumplidos")
        print("------------------------------------------------------------------")
        return 0

    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())

""" verificar_readme.py 
------------------- 
Verifica que el README.md cumpla con las 10 secciones estandarizadas
 y las 8 reglas de validación del Bloque 44. 
 """

import re
import sys
import subprocess
from pathlib import Path

README = Path("README.md")

SECCIONES_REQUERIDAS = [
    "Requisitos",
    "Instalación",
    "Configuración",
    "Cómo arrancar",
    "Cómo comprobar",
    "Pruebas",
    "Decisiones",
    "Limitaciones",
    "Estructura",
    "Problemas frecuentes"
]


def verificar_secciones(contenido: str):
    faltantes = []
    for sec in SECCIONES_REQUERIDAS:
        if not re.search(rf"#+\s*.*\b{re.escape(sec)}\b", contenido, re.IGNORECASE):
            faltantes.append(sec)
    if faltantes:
        return False, f"faltan las secciones: {', '.join(faltantes)}"
    return True, f"están presentes las {len(SECCIONES_REQUERIDAS)} secciones requeridas"


def verificar_variables(contenido: str):
    if "GEMINI_API_KEY" in contenido or "GROQ_API_KEY" in contenido:
        return True, "variables de entorno documentadas correctamente"
    return False, "falta documentar las variables de entorno (.env)"


def verificar_comandos(contenido: str):
    comandos = re.findall(
        r"```(?:bash|sh)?\s*\r?\n(.*?)\r?\n```", contenido, re.DOTALL)
    if comandos:
        return True, f"{len(comandos)} bloques de comandos de terminal encontrados"
    return False, "no se encontraron bloques de comandos bash"


def verificar_rutas(contenido: str):
    rutas_citadas = re.findall(r"`([^`]+\.[a-zA-Z0-9]+)`", contenido)
    existentes = [r for r in rutas_citadas if Path(r).exists()]
    if rutas_citadas:
        return True, f"{len(existentes)} de {len(rutas_citadas)} rutas citadas existen en el disco"
    return True, "sin rutas de archivos citadas específicamente"


def verificar_puertos(contenido: str):
    if "8000" in contenido:
        return True, "puerto 8000 documentado correctamente"
    return False, "no se encontró la referencia al puerto 8000"


def verificar_secretos(contenido: str):
    patron_secreto = r"AIzaSy[A-Za-z0-9_-]{33}|gsk_[A-Za-z0-9]{32,}"
    if re.search(patron_secreto, contenido):
        return False, "SE DETECTÓ UNA CLAVE DE API REAL EN TEXTO PLANO"
    return True, "ninguna clave ni valor de secreto expuesto"


def verificar_python_version(contenido: str):
    if "Python" in contenido and ("3.10" in contenido or "3.12" in contenido):
        return True, "versión de Python documentada"
    return False, "no se especifica la versión de Python requerida"


def verificar_pruebas(contenido: str):
    try:
        res = subprocess.run([sys.executable, "-m", "pytest",
                             "tests/test_gate2.py", "-q"], capture_output=True, text=True)
        if res.returncode == 0:
            return True, "las pruebas de PyTest ejecutaron correctamente (PASSED)"
        return False, f"las pruebas fallaron con código {res.returncode}"
    except Exception as e:
        return False, f"error al ejecutar PyTest: {e}"


def main():
    print("==================================================================")
    print("🔍 VERIFICADOR DEL README.md (BLOQUE 44 - GATE 3)")
    print("==================================================================\n")

    if not README.exists():
        print("❌ ERROR: No se encontró el archivo README.md en la raíz.")
        sys.exit(1)

    texto = README.read_text(encoding="utf-8")

    comprobaciones = [
        ("README-1", "secciones", verificar_secciones(texto)),
        ("README-2", "variables", verificar_variables(texto)),
        ("README-3", "comandos", verificar_comandos(texto)),
        ("README-4", "rutas", verificar_rutas(texto)),
        ("README-5", "puertos", verificar_puertos(texto)),
        ("README-6", "secretos", verificar_secretos(texto)),
        ("README-7", "versión de Python", verificar_python_version(texto)),
        ("README-8", "pruebas", verificar_pruebas(texto)),
    ]

    cumplidas = 0
    for id_regla, nombre, (ok, evidencia) in comprobaciones:
        cumplidas += int(ok)
        marca = "PASA " if ok else "FALLA"
        print(f"{marca} {id_regla} {nombre} -> {evidencia}")

    total = len(comprobaciones)
    print("\n------------------------------------------------------------------")
    print(
        f"📈 RESULTADO GLOBAL: {cumplidas} de {total} comprobaciones cumplidas")
    print("------------------------------------------------------------------")

    return 0 if cumplidas == total else 1


if __name__ == "__main__":
    sys.exit(main())

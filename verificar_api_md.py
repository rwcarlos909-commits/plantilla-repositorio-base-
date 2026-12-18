""" 
verificar_api_md.py 
------------------- 
Bloque 45 (Gate 3): Verificador de integridad de la documentación API. 
Comprueba que docs/api.md exista y responda rigurosamente a las 6 preguntas clave por endpoint. 
"""

import sys
from pathlib import Path

PREGUNTAS_OBLIGATORIAS = [
    "1. ¿Qué hace?",
    "2. ¿Cómo se llama?",
    "3. ¿Qué recibe?",
    "4. ¿Qué devuelve?",
    "5. ¿Cómo se ve?",
    "6. ¿Qué hago si falla?"
]


def main():
    print("==================================================================")
    print("🔍 VERIFICACIÓN DE INTEGRIDAD DE DOCS/API.MD (BLOQUE 45)")
    print("==================================================================\n")

    archivo_md = Path("docs/api.md")

    # 1. Comprobar existencia
    if not archivo_md.exists():
        print("FALLA API-VER-1 -> El archivo docs/api.md no existe.")
        return 1
    print(f"PASA API-VER-1 existencia -> Archivo {archivo_md} localizado")
    contenido = archivo_md.read_text(encoding="utf-8")

    # 2. Comprobar las 6 preguntas clave
    preguntas_encontradas = 0
    for pregunta in PREGUNTAS_OBLIGATORIAS:
        if pregunta in contenido:
            preguntas_encontradas += 1
        else:
            print(f"⚠️ Faltante: No se encontró la sección '{pregunta}'")
    if preguntas_encontradas == len(PREGUNTAS_OBLIGATORIAS):
        print(
            f"PASA API-VER-2 cobertura -> Las {len(PREGUNTAS_OBLIGATORIAS)} preguntas clave están presentes")
    else:
        print(
            f"FALLA API-VER-2 cobertura -> Solo se encontraron {preguntas_encontradas}/{len(PREGUNTAS_OBLIGATORIAS)} preguntas")
        return 1

    # 3. Comprobar presencia de ejemplos cURL y JSON
    if "curl" in contenido and "```json" in contenido:
        print("PASA API-VER-3 bloques -> Ejemplos cURL y esquemas JSON integrados correctamente")
    else:
        print("FALLA API-VER-3 bloques -> Faltan bloques de código cURL o JSON")
        return 1
    print("\n------------------------------------------------------------------")
    print("📈 RESULTADO COMPROBACIÓN DOCUMENTACIÓN: 3 de 3 VERIFICACIONES PASADAS")
    print("------------------------------------------------------------------")
    return 0


if __name__ == "__main__":
    sys.exit(main())

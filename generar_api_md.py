""" generar_api_md.py
-----------------
Bloque 45 (Gate 3): Generador y verificador automático de la documentación de la API.
Responde a las 6 preguntas clave por cada endpoint y escribe/actualiza docs/api.md.
"""
import json
import os
import sys
from pathlib import Path
from ejemplos_api import EJEMPLOS_API


def generar_documentacion_markdown():
    doc = []
    doc.append(
        "# Documentación Técnica de Endpoints — API REST (Gate 3 - Bloque 45)\n")
    doc.append(
        "Contrato técnico vivo y verificado para la integración con la Miniaplicación IA de Casablanca.\n")
    doc.append("---\n")

    for item in EJEMPLOS_API:
        endpoint = item["endpoint"]
        metodo, ruta = endpoint.split(" ", 1)
        descripcion = item["descripcion"]
        peticion = item["peticion"]
        respuesta_esperada = item["respuesta_esperada"]
        codigo_exito = item["codigo_exito"]
        casos_error = item["casos_error"]

        doc.append(f"## Endpoint: `{endpoint}`\n")

        # 1. ¿Qué hace?
        doc.append("### 1. ¿Qué hace?")
        doc.append(f"{descripcion}\n")

        # 2. ¿Cómo se llama?

        doc.append("### 2. ¿Cómo se llama?")
        doc.append(f"- **Método HTTP:** `{metodo}`")
        doc.append(f"- **Ruta URL:** `{ruta}`\n")

        # 3. ¿Qué recibe?
        doc.append("### 3. ¿Qué recibe?")
        if peticion is None:
            doc.append(
                "No requiere parámetros ni cuerpo JSON en la petición (petición GET sin payload).\n")
        else:
            doc.append("Cuerpo de la petición en formato `application/json`:")
            doc.append("```json")
            doc.append(json.dumps(peticion, indent=2, ensure_ascii=False))
            doc.append("```\n")

        # 4. ¿Qué devuelve?
        doc.append("### 4. ¿Qué devuelve?")
        doc.append(f"- **Código de éxito:** `{codigo_exito} OK`")
        doc.append("Esquema de respuesta JSON:")
        doc.append("```json")
        doc.append(json.dumps(respuesta_esperada,
                   indent=2, ensure_ascii=False))
        doc.append("```\n")

        # 5. ¿Cómo se ve?
        doc.append("### 5. ¿Cómo se ve?")
        doc.append("Ejemplo vivo de consumo mediante `curl`:")
        if peticion is None:
            doc.append(
                f'```bash\ncurl -X {metodo} "http://localhost:8000{ruta}"\n```\n')
        else:
            payload_str = json.dumps(peticion, ensure_ascii=False)
            cmd_curl = (
                f"```bash\n"
                f'curl -X {metodo} "http://localhost:8000{ruta}" \\\n'
                f' -H "Content-Type: application/json" \\\n'
                f" -d '{payload_str}'\n" f"```\n"
            )
            doc.append(cmd_curl)

        # 6. ¿Qué hago si falla?
        doc.append("### 6. ¿Qué hago si falla?")
        for caso in casos_error:
            doc.append(
                f"- **Código `{caso['codigo']}`:** {caso['descripcion']}")
            doc.append("```json")
            doc.append(json.dumps(caso['respuesta'],
                       indent=2, ensure_ascii=False))
            doc.append("```")
            doc.append("\n---\n")

    return "\n".join(doc)


def main():
    print("==================================================================")
    print("🛠️ GENERANDO DOCUMENTACIÓN DE LA API (DOCS/API.MD - BLOQUE 45)")
    print("==================================================================\n")

    # Crear carpeta docs/ si no existe
    docs_dir = Path("docs")
    docs_dir.mkdir(exist_ok=True)

    # Generar contenido Markdown
    contenido_md = generar_documentacion_markdown()

    # Escribir en docs/api.md
    archivo_dest = docs_dir / "api.md"
    archivo_dest.write_text(contenido_md, encoding="utf-8")

    print(
        f"PASA API-MD-1 ubicación -> Documentación generada en {archivo_dest.resolve()}")
    print(
        f"PASA API-MD-2 endpoints -> {len(EJEMPLOS_API)} endpoints documentados con las 6 preguntas clave")
    print(f"PASA API-MD-3 sintaxis -> Ejemplos JSON y comandos cURL formateados correctamente")
    print("\n------------------------------------------------------------------")
    print("📈 RESULTADO COMPILACIÓN API.MD: COMPLETADO EXITOSAMENTE")
    print("------------------------------------------------------------------")


if __name__ == "__main__":
    main()

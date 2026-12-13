import os
import re
import sys

# Lista de comprobaciones estáticas sobre el Dockerfile y .dockerignore


def verificar_dockerfile(ruta_dockerfile="Dockerfile"):
    if not os.path.exists(ruta_dockerfile):
        print(f"ERROR: No se encuentra el archivo '{ruta_dockerfile}'")
        return False

    with open(ruta_dockerfile, "r", encoding="utf-8") as f:
        lineas = f.readlines()

    contenido = "".join(lineas)
    errores = []

    # Regla DF-1: Versión base fija de Python
    if not re.search(r"FROM python:3\.\d+(-slim)?", contenido):
        errores.append(
            "DF-1: Debe usar una imagen base de Python con versión fija (ej. python:3.11-slim) y no 'latest'.")

    # Regla DF-2: Dependencias copiadas e instaladas antes del código fuente
    idx_copy_req = -1
    idx_copy_code = -1
    for i, l in enumerate(lineas):
        if "COPY requirements.txt" in l:
            idx_copy_req = i
        if "COPY servicio/" in l or "COPY . ." in l:
            idx_copy_code = i

    if idx_copy_req == -1 or idx_copy_code == -1 or idx_copy_req > idx_copy_code:
        errores.append(
            "DF-2: Debe copiar requirements.txt e instalar dependencias ANTES de copiar la carpeta del código servicio/.")

    # Regla DF-3: Escucha en la interfaz 0.0.0.0
    if "0.0.0.0" not in contenido:
        errores.append(
            "DF-3: El comando CMD debe especificar '--host 0.0.0.0' para escuchar peticiones externas.")

    # Regla DF-4: Usuario no-root explícito
    if "USER " not in contenido or "USER root" in contenido:
        errores.append(
            "DF-4: El Dockerfile debe declarar un usuario sin privilegios (ej. USER appuser).")

    # Regla DF-5: Ausencia de secretos en ENV o ARG
    if re.search(r"(ENV|ARG)\s+.*(KEY|SECRET|PASSWORD|TOKEN)=", contenido, re.IGNORECASE):
        errores.append(
            "DF-5: No debe declarar secretos o claves de API dentro de las instrucciones ENV o ARG.")

    # Regla DF-6: Verificación de .dockerignore
    if not os.path.exists(".dockerignore"):
        errores.append("DF-6: Falta el archivo .dockerignore en la raíz.")
    else:
        with open(".dockerignore", "r", encoding="utf-8") as f_ign:
            ign_text = f_ign.read()
        for elemento in [".env", ".git", "venv"]:
            if elemento not in ign_text:
                errores.append(
                    f"DF-6: El archivo .dockerignore debe excluir '{elemento}'.")

    # Regla DF-7: Declaración de HEALTHCHECK
    if "HEALTHCHECK" not in contenido:
        errores.append(
            "DF-7: Falta la instrucción HEALTHCHECK en el Dockerfile.")

    if errores:
        print("❌ Fallaron las siguientes reglas del Dockerfile:")
        for err in errores:
            print(f" - {err}")
        return False

    print("✅ 7 de 7 reglas del Dockerfile cumplidas correctamente.")
    return True


if __name__ == "__main__":
    exito = verificar_dockerfile()
    sys.exit(0 if exito else 1)

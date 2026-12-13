import subprocess
import time
import sys
import requests

NOMBRE_IMAGEN = "miniapp-edutech:0.1"
NOMBRE_CONTENEDOR = "contenedor-prueba-verificacion"
PUERTO_HOST = 8099


def ejecutar_comando(cmd):
    resultado = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return resultado.returncode, resultado.stdout.strip(), resultado.stderr.strip()


def verificar_imagen_en_ejecucion():
    print(f"1. Verificando existencia de la imagen '{NOMBRE_IMAGEN}'...")
    code, out, _ = ejecutar_comando(f"docker image inspect {NOMBRE_IMAGEN}")
    if code != 0:
        print(
            f" Error: La imagen '{NOMBRE_IMAGEN}' no existe. Construye la imagen primero con 'docker build -t {NOMBRE_IMAGEN} .'")
        return False

    print("2. Limpiando contenedores previos...")
    ejecutar_comando(f"docker rm -f {NOMBRE_CONTENEDOR}")

    print(f"3. Arrancando contenedor en el puerto {PUERTO_HOST}...")
    cmd_run = f"docker run -d --name {NOMBRE_CONTENEDOR} -p {PUERTO_HOST}:8000 {NOMBRE_IMAGEN}"
    code, _, err = ejecutar_comando(cmd_run)
    if code != 0:
        print(f" Error al arrancar el contenedor: {err}")
        return False

    time.sleep(3)

    try:
        print("4. Comprobando respuesta del endpoint /salud...")
        resp = requests.get(f"http://127.0.0.1:{PUERTO_HOST}/salud", timeout=5)
        if resp.status_code != 200:
            print(
                f" Error: El endpoint /salud devolvió estado {resp.status_code}")
            return False

        print("5. Verificando que el usuario no sea root...")
        _, uid, _ = ejecutar_comando(f"docker exec {NOMBRE_CONTENEDOR} id -u")
        if uid == "0":
            print(
                " Error: El proceso dentro del contenedor se está ejecutando como root (UID 0).")
            return False

        print("6. Verificando ausencia de archivos sensibles (.env / .git) dentro del contenedor...")
        _, archivos, _ = ejecutar_comando(
            f"docker exec {NOMBRE_CONTENEDOR} ls -a /app")
        if ".env" in archivos or ".git" in archivos:
            print(
                f" Error: Se encontraron archivos sensibles dentro del contenedor: {archivos}")
            return False

        print(" Comprobación completa: La imagen es segura, responde correctamente y no corre como root.")
        return True

    finally:
        print("7. Limpiando contenedor de prueba...")
        ejecutar_comando(f"docker rm -f {NOMBRE_CONTENEDOR}")


if __name__ == "__main__":
    exito = verificar_imagen_en_ejecucion()
    sys.exit(0 if exito else 1)

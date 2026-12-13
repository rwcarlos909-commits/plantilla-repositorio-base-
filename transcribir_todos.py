import os
import sys
import requests
from dotenv import load_dotenv

print(" Iniciando script de transcripción...")
# 1. Definir nombres de carpetas y archivos primero
carpeta_audios = "audios"
archivo_salida = "transcripciones_modulo3.txt"

# 2. Cargar la API Key desde .env
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print(" Error: No se encontró GROQ_API_KEY en el archivo .env")
    sys.exit(1)


# 3. Verificar existencia de la carpeta
if not os.path.exists(carpeta_audios):
    print(f" Error: La carpeta '{carpeta_audios}' no existe en el proyecto.")
    sys.exit(1)

# 4. Buscar todos los archivos de audio (ignora mayúsculas/minúsculas)
archivos_audio = sorted([
    os.path.join(carpeta_audios, f)
    for f in os.listdir(carpeta_audios)
    if f.lower().endswith((".mp3", ".mp4", ".m4a", ".wav"))
])

print(f" Archivos detectados en '{carpeta_audios}': {len(archivos_audio)}")

if not archivos_audio:
    print(f" No se encontraron archivos de audio en la carpeta '{carpeta_audios}'."
          )
    print(f"Archivos presentes en la carpeta: {os.listdir(carpeta_audios)}")
    sys.exit(1)

url = "https://api.groq.com/openai/v1/audio/transcriptions"
headers = {"Authorization": f"Bearer {api_key}"}

print(f" Procesando {len(archivos_audio)} archivos en '{archivo_salida}'...\n")


# 5. Transcribir cada archivo y escribir en el .txt consolidado
with open(archivo_salida, "w", encoding="utf-8") as out_file:
    for ruta_audio in archivos_audio:
        nombre_archivo = os.path.basename(ruta_audio)
        print(f" Transcribiendo: {nombre_archivo}...")

        out_file.write(f"\n========================================\n")
        out_file.write(f"TRANSCRIPCIÓN: {nombre_archivo}\n")
        out_file.write(f"========================================\n\n")

        try:
            with open(ruta_audio, "rb") as audio_file:
                files = {"file": (nombre_archivo, audio_file, "audio/mp3")}
                data = {
                    "model": "whisper-large-v3",
                    "response_format": "text",
                    "language": "es",
                }
                respuesta = requests.post(
                    url, headers=headers, files=files, data=data)

                if respuesta.status_code == 200:
                    texto = respuesta.text.strip()
                    out_file.write(texto + "\\n\\n")
                    print(f" ✓ {nombre_archivo} transcrito correctamente.")
                else:
                    print(
                        f" ✗ Error en {nombre_archivo} (Código {respuesta.status_code}):"
                        f" {respuesta.text}"
                    )

        except Exception as e:
            print(f" ✗ Error inesperado leyendo {nombre_archivo}: {e}")

        print(
            f"\n ¡Proceso finalizado! Todas las transcripciones están unificadas en" f" '{archivo_salida}'."

        )

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Validar clave API
api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    raise SystemExit(
        "❌ ERROR: No se encontró GROQ_API_KEY en el archivo .env")

client = Groq(api_key=api_key)

# Ruta exacta del archivo con raw string r"..."
ruta_audio = r"C:\Users\COUGAR\Desktop\AUDIOS CLASES SKILLNEST\Aud_AyudB312.mp3"

# Validar existencia del archivo antes de enviar
if not os.path.exists(ruta_audio):
    raise SystemExit(
        f"❌ ERROR: No se encuentra el archivo en la ruta:\n{ruta_audio}")

# Carpeta de salida en el Escritorio para guardar los apuntes
carpeta_apuntes = r"C:\Users\COUGAR\Desktop\Apuntes\_Bootcamp"
os.makedirs(carpeta_apuntes, exist_ok=True)
ruta_txt = os.path.join(carpeta_apuntes, "transcripcion_Aud_AyudB312.txt")

print("🎙️ Transcribiendo 'Aud_AyudB312.mp3' con Groq Whisper V3...")

with open(ruta_audio, "rb") as file:
    transcripcion = client.audio.transcriptions.create(
        file=(file.name, file.read()),
        model="whisper-large-v3",
        language="es",
        response_format="text"
    )
with open(ruta_txt, "w", encoding="utf-8") as f:
    f.write(transcripcion)
print(f"✅ ¡Transcripción completada con éxito!\n📄 Guardada en: {ruta_txt}")

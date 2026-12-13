import os

# Función para consultar el entorno de ejecución actual (desarrollo, pruebas, producción)


def consultar_entorno() -> str:
    return os.getenv("ENTORNO", "desarrollo")

# Función que verifica si existe alguna clave de API configurada en el entorno


def clave_esta_configurada() -> bool:
    clave = os.getenv("GEMINI_API_KEY") or os.getenv("GROQ_API_KEY")
    return bool(clave and clave.strip())

# Función para obtener la clave de API activa procesando la excepción en caso de ausencia


def obtener_clave_api() -> str:
    clave = os.getenv("GEMINI_API_KEY") or os.getenv("GROQ_API_KEY")
    if not clave or not clave.strip():
        raise RuntimeError(
            "Falta configurar la variable de entorno GEMINI_API_KEY o GROQ_API_KEY en el entorno."
        )
    return clave

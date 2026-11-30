# ==============================================================================
# BLOQUE 18 - HOJA 2: CHAIN MULTITAREA DE 3 PASOS CON LANGCHAIN Y GROQ
# ==============================================================================
# 1. Cargamos las variables de entorno para leer GROQ_API_KEY desde el archivo .env
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()


# 2. Importamos las herramientas clave de LangChain

# ------------------------------------------------------------------------------
# PASO 1: Configurar el modelo de lenguaje (ChatGroq)
# ------------------------------------------------------------------------------
# Usamos temperature=0 para asegurar respuestas estables y deterministas
modelo = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# ------------------------------------------------------------------------------
# PASO 2: Definir las 3 plantillas de prompt independientes
# ------------------------------------------------------------------------------

# Paso A: Extraer puntos clave

plantilla_paso1 = PromptTemplate.from_template(
    "Lee el siguiente texto y extrae únicamente sus 3 puntos clave principales:\n\n{texto_original}")

# Paso B: Simplificar el lenguaje

plantilla_paso2 = PromptTemplate.from_template(
    "Toma estos puntos clave y reescríbelos en un lenguaje muy sencillo, "
    "sin modismos ni jerga técnica compleja:\n\n{puntos_clave}"
)

# Paso C: Formatear en viñetas Markdown
plantilla_paso3 = PromptTemplate.from_template(
    "Convierte el siguiente texto simplificado en una lista ordenada de viñetas Markdown "
    "con un tono profesional y limpio:\n\n{texto_simplificado}"
)

# ------------------------------------------------------------------------------
# PASO 3: Construir la Cadena Multitarea (LCEL) con StrOutputParser y Lambdas
# ------------------------------------------------------------------------------
# ¿POR QUÉ 'StrOutputParser()'?
# Extrae la propiedad .content de AIMessage como un string limpio.
# ¿POR QUÉ 'lambda'?
# PromptTemplate espera un diccionario {"variable": valor}. La lambda toma el string
# emitido por el paso anterior y lo envuelve en la clave exacta del siguiente prompt.

cadena_tres_pasos = (
    # --- ETAPA 1: Extracción de puntos clave ---
    plantilla_paso1
    | modelo
    | StrOutputParser()  # Salida: string con los puntos clave
    # Mapeo al nombre de variable del paso 2
    | (lambda puntos: {"puntos_clave": puntos})

    # --- ETAPA 2: Simplificación de lenguaje ---
    | plantilla_paso2
    | modelo
    | StrOutputParser()  # Salida: string con texto simplificado
    # Mapeo al nombre de variable del paso 3
    | (lambda simple: {"texto_simplificado": simple})

    # --- ETAPA 3: Formateo final en Markdown ---
    | plantilla_paso3
    | modelo
    | StrOutputParser()  # Salida final: string formateado en Markdown )

)


# ------------------------------------------------------------------------------
# PASO 4: Invocación de la Cadena Completa con un Texto de Ejemplo
# ------------------------------------------------------------------------------

if __name__ == "__main__":
    print("------------------------------------------------------------------")
    print(" EJECUTANDO CADENA DE 3 PASOS (EXTRACCIÓN ➔ SIMPLIFICACIÓN ➔ MARKDOWN)")
    print("------------------------------------------------------------------\n")

    # Texto de prueba sobre vinculación laboral en la Quinta Región
    texto_ejemplo = """ 
    La educación técnico-profesional en la Región de Valparaíso enfrenta el desafío de 
    alinear los perfiles de egreso de los liceos agrícolas y de mantenimiento con la creciente 
    demanda de competencias digitales, automatización e hidráulica en las industrias agroindustriales locales. 
    Esta brecha dificulta la inserción laboral directa de los jóvenes y exige fortalecer la convalidación 
    de ramos con centros de formación técnica superiores. 
    """

    print("📄 Texto original cargado.")
    print("⏳ Procesando los 3 pasos en serie mediante Groq...\n")

    # Invocamos la cadena completa pasando la variable requerida en el primer paso
    resultado_final = cadena_tres_pasos.invoke(
        {"texto_original": texto_ejemplo})
    print("✅ RESULTADO FINAL DE LA CADENA:\n")
    print(resultado_final)
    print("\n------------------------------------------------------------------")

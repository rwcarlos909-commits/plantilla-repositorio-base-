# ==============================================================================
# BLOQUE 18 - HOJA 1: PRIMERA CHAIN DE LANGCHAIN CON GROQ
# ==============================================================================
# 1. Cargamos las variables de entorno para leer GROQ_API_KEY desde el archivo .env
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

# 2. Importamos los componentes clave de LangChain y el conector de Groq

# ------------------------------------------------------------------------------
# PASO 1: Definir la plantilla parametrizada (PromptTemplate)
# ------------------------------------------------------------------------------
# ¿QUÉ HACE?: Aísla las variables dinámicas {tema} y {area} del texto fijo del prompt.
# ¿POR QUÉ?: Evita errores de concatenación manual y valida las variables antes de la consulta.
plantilla_explicacion = PromptTemplate.from_template(
    "Explica el concepto de {tema} en un párrafo conciso, "
    "orientado a alguien que recién empieza en {area}."
)

# ------------------------------------------------------------------------------
# PASO 2: Configurar el Modelo de Lenguaje (ChatGroq)
# ------------------------------------------------------------------------------
# ¿QUÉ HACE?: Conecta con el proveedor Groq usando tu modelo configurado.
# ¿POR QUÉ?: Lee automáticamente GROQ_API_KEY desde las variables de entorno.
modelo = ChatGroq(
    model="openai/gpt-oss-120b",  # Tu modelo de Groq configurado
    temperature=0  # 0 = Determinista (preciso), > 0.5 = Creativo
)
# ------------------------------------------------------------------------------
# PASO 3: Unir la Plantilla y el Modelo con el Operador Tubería (|)
# ------------------------------------------------------------------------------
# ¿QUÉ HACE?: Conecta la salida de la plantilla directamente con la entrada del modelo.
cadena_simple = plantilla_explicacion | modelo
# ------------------------------------------------------------------------------
# PASO 4: Invocación de la Cadena y Visualización de Resultados
# ------------------------------------------------------------------------------
if __name__ == "__main__":
    print("------------------------------------------------------------------")
    print(" EJECUTANDO CADENA SIMPLE CON GROQ (openai/gpt-oss-120b)")
    print("------------------------------------------------------------------\n")
    # Invocamos la cadena enviando las variables de entrada requeridas
    datos_entrada = {"tema": "tokenización",
                     "area": "procesamiento de lenguaje natural (NLP)"}
    # .invoke() procesa la plantilla y envía la petición a Groq
    respuesta = cadena_simple.invoke(datos_entrada)
    # Imprimimos el contenido devuelto en el objeto AIMessage
    print("📝 Respuesta devuelta por Groq:\n")
    print(respuesta.content)
    print("\n------------------------------------------------------------------")

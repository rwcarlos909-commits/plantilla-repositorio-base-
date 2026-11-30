# ==============================================================================
# SCRIPT DE DECISIÓN DE PERSONALIZACIÓN - ACTIVIDAD CORE BLOQUE 30
# Proyecto: miniappedtech_rural
# Ubicación del archivo: plantilla-repositorio-base/decision.py
# ==============================================================================
import os


def recomendar_estrategia(respuestas):
    """
    Evalúa las 5 preguntas cuantitativas de arquitectura y calcula los puntos
    para RAG, Fine-Tuning Completo y PEFT (Adapters).
    """
    # Inicializamos el diccionario de puntuación para las tres técnicas
    puntos = {"RAG": 0, "Fine-tuning completo": 0, "PEFT": 0}

    # Pregunta 1: ¿La información factual cambia seguido (ej. convocatorias SENCE/empleo mensual)?
    if respuestas["informacion_cambia_seguido"]:
        puntos["RAG"] += 3

    # Pregunta 2: ¿Hay problemas frecuentes de formato JSON o tono inconsistente en el modelo?
    if respuestas["problema_de_formato_o_tono"]:
        puntos["PEFT"] += 2
        puntos["Fine-tuning completo"] += 1

    # Pregunta 3: ¿Contamos con un dataset masivo (>1000 ejemplos) y perfectamente etiquetado?
    if respuestas["dataset_grande_y_de_calidad"]:
        puntos["Fine-tuning completo"] += 2
        puntos["PEFT"] += 1

    # Pregunta 4: ¿Buscamos costo $0 USD, iterar rápido y presupuesto acotado?
    if respuestas["presupuesto_limitado_o_iterar_rapido"]:
        puntos["RAG"] += 2
        puntos["PEFT"] += 1

    # Pregunta 5: ¿Requerimos múltiples adaptaciones para distintas regiones/usos sobre el mismo modelo?
    if respuestas["necesita_multiples_variantes"]:
        puntos["PEFT"] += 2

    # Obtenemos el puntaje máximo alcanzado entre las opciones
    maximo = max(puntos.values())

    # Extraemos TODAS las técnicas que empatan en el puntaje máximo (evita ocultar empates)
    ganadoras = [tecnica for tecnica, p in puntos.items() if p == maximo]
    return puntos, ganadoras


def generar_esqueleto_decision(problema, puntos, ganadoras):
    """
    Genera el contenido estructurado en Markdown con las 4 secciones
    obligatorias para la entrega de la Actividad Core. 
    """
    empate = len(ganadoras) > 1
    lineas = []

    lineas.append("# Decision de personalizacion")
    lineas.append("")
    lineas.append("## 1. El problema")
    lineas.append(problema)
    lineas.append("")
    lineas.append("## 2. Resultado del metodo de decision")
    # Ordenamos de mayor a menor puntaje para mejor visualización
    for tecnica, p in sorted(puntos.items(), key=lambda x: -x[1]):
        lineas.append(f"- {tecnica}: {p} puntos")
    if empate:
        lineas.append("")
        lineas.append(f"**Empate entre: {', '.join(ganadoras)}**")
        lineas.append("")
        lineas.append("## 3. Tecnica elegida y por que")
        lineas.append(
            "[COMPLETAR: el puntaje no resolvio el empate solo -- justifica aqui con criterio propio]")
    else:
        lineas.append("")
        lineas.append("## 3. Tecnica elegida y por que")
        lineas.append(f"Se elige **{ganadoras}** como la técnica principal. Dado que la información territorial "
                      "y de capacitaciones en Chile cambia periódicamente por comuna, RAG nos permite actualizar el "
                      "conocimiento en ChromaDB en minutos sin incurrir en costos de reentrenamiento ni etiquetado humano.")
        lineas.append("")
        lineas.append("## 4. Que necesitarias para ejecutarla")
        lineas.append("Para ejecutar la solución RAG se requiere indexar el corpus de datos públicos territoriales en "
                      "ChromaDB (documentos de convocatorias SENCE y ofertas de empleo local por comuna) y actualizar la base de datos "
                      "vectorial al menos 1 vez al mes.")
    return "\n".join(lineas)


# ============================================================================== #
# EJECUCIÓN DEL SCRIPT CON LAS RESPUESTAS FACTUALES DE MINIAPPEDTECH\_RURAL #
# ============================================================================== #
if __name__ == "__main__":
    # Respuestas fundamentadas para nuestro asistente territorial miniappedtech_rural #
    respuestas_mi_caso = {
        # Las becas SENCE y empleos comunales cambian mes a mes #
        "informacion_cambia_seguido": True,
        # El prompt actual genera respuestas claras en texto plano #
        "problema_de_formato_o_tono": False,
        # No poseemos miles de ejemplos etiquetados a mano #
        "dataset_grande_y_de_calidad": False,
        # Queremos desarrollo con costo $0 USD y rápida iteración #
        "presupuesto_limitado_o_iterar_rapido": True,
        # Un único pipeline con filtrado por comuna es suficiente #
        "necesita_multiples_variantes": False,
    }

# 1. Calculamos la puntuación de las estrategias #
puntos, ganadoras = recomendar_estrategia(respuestas_mi_caso)
print("==================================================")
print("📊 RESULTADO DEL MÉTODO DE DECISIÓN (MINIAPPEDTECH_RURAL)")
print("==================================================")
print(f"Puntajes: {puntos}")
print(f"Técnica(s) Ganadora(s): {ganadoras}\n")

# 2. Definición factual del problema de nuestro proyecto#
problema_proyecto = (
    "El asistente miniappedtech_rural requiere responder consultas sobre oportunidades de formación #"
    "y empleo local acotadas a la geolocalización del usuario en Chile. La información de convocatorias #"
    "y programas comunales cambia constantemente y requiere actualización oportuna a costo de infraestructura $0 USD.")

# 3. Generación del archivo Markdown ejecutable#
esqueleto_markdown = generar_esqueleto_decision(
    problema_proyecto, puntos, ganadoras)

# 4. Guardado directo en la raíz del proyecto#
nombre_archivo = "decision_personalizacion.md"
with open(nombre_archivo, "w", encoding="utf-8") as f:
    f.write(esqueleto_markdown)
print(
    f"✅ ¡Archivo '{nombre_archivo}' generado con éxito en la raíz del proyecto!")
print("==================================================")

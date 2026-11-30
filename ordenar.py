import os
import shutil

# 1. Crear carpetas destino si no existen
carpetas = ["src", "tests", "data", "scripts"]
for c in carpetas:
    os.makedirs(c, exist_ok=True)

# 2. Diccionario con los archivos a mover
mover = {
    "src": [
        "agente_base.py",
        "agente_memoria.py",
        "cadena_tres_pasos.py",
        "enrutamiento.py",
        "indexar_corpus.py",
        "pipeline_texto.py",
        "probar_resiliencia_vectorstore.py",
        "recuperar_y_responder_rag.py",
    ],
    "tests": [
        "evaluar_recuperacion_rag.py",
        "registrar_rendimiento_rag.py",
    ],
    "data": [
        "dataset_mvp.py",
        "registros-latencia-costo.json",
        "resultados_metricas.json",
        "revision_manual.json",
        "revision_manual.py",
    ],
    "scripts": [
        "transcribir_clase.py",
        "transcribir_bloque29.py",
        "evaluar_bloque17.py",
        "practica_bloque16.py",
        "practica_bloque17.py",
        "Bloque18_hoja1.py",
        "Bloque18_hoja2.py",
    ]
}

# 3. Incluir todos los test_*.py automáticamente en tests
for f in os.listdir("."):
    if f.startswith("test_") and f.endswith(".py"):
        mover["tests"].append(f)

# 4. Mover archivos con comprobación previa
for destino, archivos in mover.items():
    for archivo in archivos:
        if os.path.exists(archivo):
            shutil.move(archivo, os.path.join(destino, archivo))
            print(f"✅ Movido: {archivo} -> {destino}/")

print("\n🎉 ¡Proyecto reorganizado con éxito!")

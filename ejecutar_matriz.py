""" 
ejecutar_matriz.py Ejecutor Automatizado de 
la Matriz de Pruebas con Registro 
"""

import hashlib
import importlib
import json
import sys
from datetime import date
from pathlib import Path
from servicio.cadena import ejecutar_cadena_completa

CLASIFICACIONES = ("defecto", "expectativa", "limitacion", "entorno")


def cargar_matriz(nombre="matriz_pruebas"):
    return importlib.import_module(nombre).MATRIZ


def huella_matriz(matriz):
    texto = json.dumps(matriz, sort_keys=True, ensure_ascii=True)
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()[:12]


def evaluar_escenario(esc, res_dict, status_code=200):
    esp = esc["esperado"]
    motivos = []

    if status_code != esp["estado"]:
        motivos.append(f"estado {status_code}, se esperaba {esp['estado']}")

    txt = json.dumps(res_dict, ensure_ascii=False).lower()
    for c in esp.get("contiene", []):
        if c.lower() not in txt:
            motivos.append(f"falta {c!r}")

    return motivos


def correr_matriz(matriz):
    resultados = []
    for esc in matriz:
        pet = esc["peticion"]
        m_id = esc["id"]
        m_tipo = esc["tipo"]
        m_esc = esc["escenario"]

        try:
            if pet["metodo"] == "POST":
                res = ejecutar_cadena_completa(pet["json"])
                status = 200
            else:
                res = {"respuesta": "OK"}
                status = 200

            motivos = evaluar_escenario(esc, res, status)
            paso = len(motivos) == 0

            resultados.append({
                "id": m_id,
                "tipo": m_tipo,
                "escenario": m_esc,
                "pasa": paso,
                "motivos": motivos,
                "hallazgo": esc.get("hallazgo"),
            })
            print(f"{'PASA ' if paso else 'FALLA'} {m_id} {m_tipo:8} | {m_esc}")
            for m in motivos:
                print(f" -> {m}")

        except Exception as e:
            # Captura de rechazos en frontera (Pydantic / 422)
            status = 422
            res = {"error": str(e)}
            motivos = evaluar_escenario(esc, res, status)
            paso = len(motivos) == 0

            resultados.append({
                "id": m_id,
                "tipo": m_tipo,
                "escenario": m_esc,
                "pasa": paso,
                "motivos": motivos,
                "hallazgo": esc.get("hallazgo"),
            })
            print(f"{'PASA ' if paso else 'FALLA'} {m_id} {m_tipo:8} | {m_esc}")

    return resultados


def escribir_registro(matriz, resultados):
    Path("docs").mkdir(exist_ok=True)
    pasan = sum(1 for r in resultados if r["pasa"])
    total = len(resultados)
    lineas = [
        "# Matriz de Pruebas",
        "",
        f"Fecha: {date.today().isoformat()}",
        f"Huella de la matriz: {huella_matriz(matriz)}",
        f"Escenarios: {pasan} de {total} cumplidos",
        "",
        "| ID | Tipo | Escenario | Resultado | Hallazgo |",
        "|---|---|---|---|---|",
    ]

    for r in resultados:
        res_str = "PASA" if r["pasa"] else "FALLA"
        hal = r["hallazgo"].get("decision", "") if r["hallazgo"] else ""
        lineas.append(
            f"| {r['id']} | {r['tipo']} | {r['escenario']} | {res_str} | {hal} |")

    with open("docs/matriz_pruebas.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")

    print(
        f"\n✅ Registro escrito en docs/matriz_pruebas.md ({pasan}/{total} pasados).")


if __name__ == "__main__":
    m = cargar_matriz()
    res = correr_matriz(m)

    if "--escribir" in sys.argv:
        escribir_registro(m, res)

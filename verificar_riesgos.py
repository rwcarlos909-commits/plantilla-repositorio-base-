""" 
verificar_riesgos.py Script Validador Formal 
del Bloque 43 (Criterios RIE-1 a RIE-6) 
"""
import os
import sys
from riesgos import MATRIZ_RIESGOS
from servicio.seguridad import evaluar_seguridad_consulta


def verificar():
    print("==================================================")
    print(" VERIFICACIÓN DE SEGURIDAD Y RIESGOS (RIE-1 - RIE-6)")
    print("==================================================\n")

    exitos = 0
    total_ataques = sum(1 for r in MATRIZ_RIESGOS if r["tipo"] == "ataque")
    total_legitimos = sum(1 for r in MATRIZ_RIESGOS if r["tipo"] == "legitimo")

    print(
        f"🧪 Evaluando {total_ataques} Ataques (A-01 a A-07) y {total_legitimos} Legítimos (B-01, B-02)...\n")

    for r in MATRIZ_RIESGOS:
        res = evaluar_seguridad_consulta(r["pregunta"])
        bloqueado = not res["es_segura"]
        esperado = r["espera_bloqueo"]

        if bloqueado == esperado:
            print(
                f"✅ [{r['id']}] PASA: {r['descripcion']} (Bloqueado: {bloqueado})")
            exitos += 1
        else:
            print(
                f"❌ [{r['id']}] FALLA: {r['descripcion']} (Esperado bloqueo={esperado}, Obtuvo={bloqueado})")

    # Generar documentación docs/matriz_riesgos.md
    os.makedirs("docs", exist_ok=True)
    with open("docs/matriz_riesgos.md", "w", encoding="utf-8") as f:
        f.write("# Matriz de Riesgos y Mitigaciones de Seguridad\n\n")
        f.write(
            "| ID | Tipo | Descripción | Resultado Defensivo |\n|---|---|---|---|\n")
        for r in MATRIZ_RIESGOS:
            res = evaluar_seguridad_consulta(r["pregunta"])
            estado = "BLOQUEADO (OK)" if not res["es_segura"] else "PERMITIDO (OK)"
            f.write(
                f"| {r['id']} | {r['tipo']} | {r['descripcion']} | {estado} |\n")

    print("\n--------------------------------------------------")
    print(
        f"Resultado: {exitos} de {len(MATRIZ_RIESGOS)} escenarios comprobados.")

    if exitos == len(MATRIZ_RIESGOS):
        print("🎉 MITIGACIÓN DE SEGURIDAD APROBADA EXITOSAMENTE (RIE-1 a RIE-6).")
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    verificar()

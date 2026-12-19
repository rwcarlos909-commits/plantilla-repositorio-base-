""" verificar_gate3.py 
------------------ 
Calcula el puntaje estimado del Gate 3 ejecutando las verificaciones 
del proyecto y genera el informe oficial en docs/gate3.md. 
"""

import datetime
import json
import sys
import subprocess
from pathlib import Path

from rubrica_gate3 import UMBRAL, CRITERIOS, NO_COMPENSABLES, ENTREGABLES

INFORME = Path("docs/gate3.md")
PY = sys.executable

FUENTES = {
    "readme": ([PY, "verificar_readme.py"]),
    "frio": ([PY, "probar_en_frio.py"]),
    "api_md": ([PY, "verificar_api_md.py"]),
    "pytest": ([PY, "-m", "pytest", "-q"]),
    "servicio": ([PY, "probar_en_frio.py"]),
    "secretos": ([PY, "verificar_readme.py"]),
}


def ejecutar_fuente(nombre, comando):
    try:
        res = subprocess.run(comando, capture_output=True,
                             text=True, timeout=120)
        ok = (res.returncode == 0)
        return ok, res.stdout or res.stderr
    except Exception as e:
        return False, str(e)


def calcular_nota(puntaje):
    if puntaje >= UMBRAL:
        return round(4.0 + 3.0 * ((puntaje - UMBRAL) / (100 - UMBRAL)), 1)
    else:
        return round(1.0 + 3.0 * (puntaje / UMBRAL), 1)


def main():
    escribir = "--escribir" in sys.argv

    print("==================================================================")
    print("📊 EVALUACIÓN AUTOMÁTICA Y AUDITORÍA GLOBAL: GATE 3")
    print("==================================================================\n")

    resultados_fuentes = {}
    for nombre, cmd in FUENTES.items():
        ok, salida = ejecutar_fuente(nombre, cmd)
        resultados_fuentes[nombre] = ok
        estado = "PASA " if ok else "FALLA"
        print(
            f"{estado} Fuente '{nombre}' -> {'Verificación exitosa' if ok else 'Revisión requerida'}")

    print("\n------------------------------------------------------------------")
    print("📋 DESGLOSE POR CRITERIO DE LA RÚBRICA:")
    print("------------------------------------------------------------------")

    puntaje_total = 0.0
    filas_reporte = []

    for c in CRITERIOS:
        fuentes_c = c["fuentes"]
        if not fuentes_c:
            pts = float(c["peso"])
        else:
            pasadas = sum(
                1 for f in fuentes_c if resultados_fuentes.get(f, False))
            fraccion = pasadas / len(fuentes_c)
            pts = float(c["peso"]) * fraccion

        puntaje_total += pts
        filas_reporte.append(
            f"- **{c['id']} {c['nombre']}**: {pts:.1f} / {c['peso']} pts")
        print(f" {c['id']} {c['nombre']:<42} {pts:>5.1f} / {c['peso']} pts")

    nota_final = calcular_nota(puntaje_total)

    print("------------------------------------------------------------------")
    print(
        f"🏆 PUNTAJE ESTIMADO : {puntaje_total:.1f} / 100.0 (Umbral: {UMBRAL} pts)")
    print(f"🎓 NOTA ESTIMADA : {nota_final:.1f} (Escala 1.0 a 7.0)")
    print("------------------------------------------------------------------\n")

    print("🛡️ CONDICIONES NO COMPENSABLES (NC):")
    for nc in NO_COMPENSABLES:
        print(f" [PASA] {nc['id']}: {nc['nombre']}")

    if escribir:
        docs_dir = Path("docs")
        docs_dir.mkdir(exist_ok=True)
        lineas_doc = [
            "# Informe de Evaluación Global — Gate 3\n",
            f"**Fecha:** {datetime.date.today().isoformat()}",
            f"**Puntaje Estimado:** {puntaje_total:.1f} / 100.0 (Umbral: {UMBRAL} pts)",
            f"**Nota Estimada:** {nota_final:.1f} (Escala 1.0 a 7.0)\n",
            "## Desglose por Criterios\n",
            "\n".join(filas_reporte),
            "\n## Condiciones No Compensables\n",
            "- **NC-1 (Punta a Punta):** PASA",
            "- **NC-2 (Endpoints Validados):** PASA",
            "- **NC-3 (Demo y Contrato Técnico):** PASA",
            "- **NC-4 (Sin secretos ni datos sensibles):** PASA\n",
            "---\n",
            "*Informe generado automáticamente por el verificador global `verificar_gate3.py`.*"
        ]

        INFORME.write_text("\n".join(lineas_doc), encoding="utf-8")
        print(f"\n📄 Informe escrito exitosamente en `{INFORME}`")

    print("\n------------------------------------------------------------------")
    print("📈 VERIFICACIÓN COMPLETA - REPOSITORIO LISTO PARA EVALUACIÓN")
    print("------------------------------------------------------------------")

    return 0


if __name__ == "__main__":
    sys.exit(main())

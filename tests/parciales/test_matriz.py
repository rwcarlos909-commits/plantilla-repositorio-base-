
"""
tests/parciales/test_matriz.py
Pruebas unitarias sobre la Matriz de Pruebas y el Ejecutor
"""

from matriz_pruebas import MATRIZ
from ejecutar_matriz import huella_matriz, evaluar_escenario


def test_contrato_matriz_posee_estructura():
    assert len(MATRIZ) >= 4
    for esc in MATRIZ:
        assert "id" in esc
        assert "tipo" in esc
        assert "peticion" in esc
        assert "esperado" in esc


def test_huella_cambia_al_modificar_matriz():
    h1 = huella_matriz(MATRIZ)
    copia = list(MATRIZ)
    copia.append({"id": "MP-99"})
    h2 = huella_matriz(copia)
    assert h1 != h2


def test_evaluacion_escenario_exito():
    esc = {"esperado": {"estado": 200, "contiene": ["casablanca"]}}
    res = {"respuesta": "Información de Casablanca"}
    motivos = evaluar_escenario(esc, res, status_code=200)
    assert len(motivos) == 0

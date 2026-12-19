# Matriz de Pruebas

Fecha: 2026-12-17
Huella de la matriz: 1fedfc2c9fd3
Escenarios: 5 de 5 cumplidos

| ID | Tipo | Escenario | Resultado | Hallazgo |
|---|---|---|---|---|
| MP-01 | valido | Consulta en mayúsculas con espacios sobrantes | PASA |  |
| MP-02 | invalido | Cuerpo JSON sin el campo obligatorio pregunta | PASA |  |
| MP-03 | borde | Pregunta de 501 caracteres (supera el límite de 500) | PASA |  |
| MP-04 | borde | Consulta con tilde escrita como signo suelto NFD | PASA |  |
| MP-05 | invalido | Pregunta compuesta únicamente por espacios en blanco | PASA |  |

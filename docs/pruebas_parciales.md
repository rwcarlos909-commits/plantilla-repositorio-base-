# Plan de Pruebas Parciales por Componente 

**Proyecto:** MiniApp Edutech Casablanca 
**Bloque:** 39 - Pruebas Parciales, Contratos y Diagnóstico de Integración 
**Fecha:** 2026-12-14 

--- 

##  Matriz de Pruebas Parciales e Inyección de Defectos (7 Columnas) 

| Componente | Test ID | Entrada de Prueba | Doble / Mock | Salida Esperada | Defecto Inyectado | Resultado Diagnóstico | 
|---|---|---|---|---|---|---| 
| `recuperar` | TP-01 | `{"pregunta": "liceo"}` | `CORPUS_CASABLANCA` | `ResultadoRecuperacion` con docs de Casablanca | 
**D1:** Renombrar clave `contenido` a `texto` | **CONTRATO:** `ValidationError` inmediato en frontera |
| `construir_prompt` | TP-02 | `ResultadoRecuperacion` válido | None (Función pura) | `PromptEnsamblado` con fuentes y links | 
**D2:** Omitir campo `enlace` en el prompt | **TEST PARCIAL:** Falla aserción de inclusión de links | 
| `generar` | TP-03 | `PromptEnsamblado` | `MockLLM(fail=True)` | `RespuestaModeloRaw` o excepción controlada | 
**D3:** Retorno `None` por timeout de API | **CONTRATO:** Falla validación Pydantic `str` requerido |
| `empaquetar` | TP-04 | `RespuestaModeloRaw` + `ResultadoRecuperacion` | Reloj interno mock | `RespuestaFinalEmbalada` con `trace_id` y `fuentes` | **D4:** Devolver `fuentes` como `None` en lugar de `list` | **CONTRATO:** `ValidationError` en campo `fuentes` | 
| Cadena Global | TP-05 | `{"pregunta": "ab"}` (longitud corta) | None | Error HTTP 422 o `ValidationError` | **D5:** Entrada inválida < 3 caracteres | **GUARDIA FRONTERA:** Rechazo directo antes de ejecutar RAG | 

--- 

##  Principio de Diagnóstico 
Las pruebas parciales permiten identificar el componente exacto que origina un fallo en menos de 1 segundo, evitando búsquedas a ciegas en la ejecución de extremo a extremo.

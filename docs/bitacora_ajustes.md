# Bitácora de Ajustes Iterativos 
**Proyecto:** MiniApp Edutech Casablanca 
**Bloque:** 40 - Ejecución End-to-End y Ajuste Iterativo 
**Fecha:** 2026-12-14 

--- 

##  Ciclo de Ajuste Iterativo 

### Iteración 1: Calibración Inicial del Corpus y Citas (Liceo / SENCE / OMIL) 
* **Objetivo:** Garantizar que las respuestas sobre especialidades y cursos incluyan los enlaces oficiales en el contrato de fuentes. 
* **Ajuste Realizado:** En `servicio/cadena.py`, se integró el campo `enlace` explícito en los objetos `DocumentoRecuperado`. 
* **Resultado:** Se elevó el cumplimiento de citas explícitas en los escenarios ESC-01 a ESC-03 al 100%. 

### Iteración 2: Priorización Territorial Local/Rural (Quintay / Lagunillas) 
* **Objetivo:** Asegurar que consultas desde zonas rurales reciban contexto enfocado en la comuna antes de expandir la búsqueda. 
* **Ajuste Realizado:** Modificación del prompt en `construir_prompt` reforzando la regla: *"Priorizar oferta local de Casablanca y sus localidades (Quintay, Lagunillas)"*. 
* **Resultado:** Escenarios ESC-04 y ESC-05 pasaron con éxito. 

### Iteración 3: Verificación de Escenarios de Control y No Regresión 
* **Objetivo:** Verificar que las optimizaciones no rompieran los escenarios de control (ESC-11 y ESC-12). 
* **Verificación:** ESC-11 mantiene enlaces HTTP activos y ESC-12 mantiene latencia en \~15 ms (SLA < 4000 ms).

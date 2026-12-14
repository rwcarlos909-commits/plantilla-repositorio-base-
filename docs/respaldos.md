# Documentación y Guía de Componentes de Respaldo 
**Proyecto:** MiniApp Edutech Casablanca 
**Bloque:** 41 - Componentes de Respaldo y Registro de Ejecución 
**Fecha:** 2026-12-14 

--- 

##  Política y Filosofía de Respaldos 

1. **Mismo Contrato de Datos:** El modelo de respaldo (`ModeloRespaldo`) implementa estrictamente la misma firma de salida (`RespuestaModeloRaw`) que la pieza de producción, marcando la bandera `es_respaldo=True`. 
2. **Control Transparente por Variable de Entorno:** Se activa o desactiva mediante `PERMITIR_RESPALDO=1` o `PERMITIR_RESPALDO=0`. 
3. **Visibilidad en Endpoint `/salud`:** Si la API principal pierde sus credenciales y `PERMITIR_RESPALDO=0`, el endpoint `/salud` se declara **No Sano (HTTP 503)**. Si `PERMITIR_RESPALDO=1`, se declara **Sano (HTTP 200)** informando el modelo activo. 
4. **Declaración en Registro de Ejecución:** Todo uso del modelo de respaldo durante las pruebas debe declararse explícitamente en el acta de ejecución.

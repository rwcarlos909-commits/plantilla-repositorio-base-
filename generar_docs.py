import os
docs_dir = "docs"
os.makedirs(docs_dir, exist_ok=True)

# 1. Ficha de Diseño Funcional con tus RF y RNF completos
ficha_md = """# Ficha de Diseño Funcional

## 1. Problema de Negocio y Diagnóstico Territorial

### 1.1. Contexto Operativo y Cuello de Botella Local
El equipo de la Oficina Municipal de la Juventud y de la Oficina Municipal de Información
Laboral (OMIL) de Casablanca atiende mensualmente cerca de 320 consultas presenciales y
telefónicas de jóvenes sobre orientación vocacional, capacitaciones y subsidios al empleo.
Actualmente, el personal orientador destina en promedio 15 minutos por usuario realizando
búsquedas manuales fragmentadas entre archivos PDF no centralizados, portales web gubernamentales
y carpetas físicas. Esta dispersión genera demoras sustanciales y el riesgo constante de entregar
información desactualizada sobre plazos y requisitos.

### 1.2. Diagnóstico Sistémico y Brecha Productivo-Formativa
Existe una desconexión estructural y un desfase temporal entre la oferta formativa/educativa disponible
y las calificaciones reales demandadas por la industria local, en un contexto caracterizado por:
- Revolución tecnológica e industrial en los requerimientos del mercado.
- Inestabilidad laboral y recambio generacional que exigen reconversión continua.
- Desarticulación entre actores (sociales, estatales y empresariales).

### 1.3. Propuesta de Solución y Meta de Servicio (SLA)
Un copiloto de inteligencia artificial que permita a orientadores y usuarios en puntos comunitarios consultar
la oferta educativa, laboral y de subsidios, entregando respuestas precisas y verificables en menos de 4 segundos
con su documento de respaldo oficial.

### 1.4. Escalabilidad y Replicabilidad Comunal
# El servicio posee una arquitectura modular y replicable. Aunque se despliega inicialmente en Casablanca, está
diseñado para transferirse a cualquier otra comuna del país adaptando sus propias fuentes y caracterizaciones territoriales.

---

## 2. Requerimientos y Alcance (MVP)

### 2.1. Requerimientos Funcionales (RF)

- **RF-01 (API REST e Intermediación):** Consulta en lenguaje natural a la API REST que retorna un objeto JSON estructurado.
- **RF-02 (Citas Explícitas y Enlaces):** Cita explícita de fuentes oficiales (MINEDUC, SENCE, OMIL) con su ruta de acceso/enlace directo.
- **RF-03 (Filtrado y Priorización Local/Rural):** Filtrado por vulnerabilidad (RSH), edad y localidad (Casablanca Centro, Quintay, Lagunillas),
 priorizando recursos comunales locales para usuarios rurales de baja conectividad.
- **RF-04 (Mecanismo de Retroalimentación):** Registro de valoración de utilidad (útil / no útil).
- **RF-05 (Interfaz Web e Historial):** Interfaz web gráfica independiente que mantiene el historial completo de sesión.
- **RF-06 (Extracción de Vacantes en Vivo):** Conexión en tiempo real para scraping de ofertas laborales activas.

### 2.2. Requerimientos No Funcionales (RNF)

- **RNF-01 (Latencia):** Tiempo de respuesta < 4 segundos en el 90% de las consultas.
- **RNF-02 (Gobernanza PII):** Logs sin texto completo de preguntas ni PII (RUT, Nombres), registrando solo caracteres, localidad y código HTTP.
- **RNF-03 (Concurrencia):** Soporte de al menos 1.000 consultas concurrentes.
- **RNF-04 (Contenerización):** Despliegue en Docker y soporte de escalabilidad en Kubernetes.
- **RNF-05 (Autenticación):** Integración con OAuth 2.0.
- **RNF-06 (Observabilidad):** Monitoreo y alertas de degradación en tiempo real.
- **RNF-07 (Respaldos):** Backup automático en la nube.
- **RNF-08 (Analítica):** Generación de reportes y métricas de uso comunal.
- **RNF-09 (Versionado):** Control de versiones en Git.
- **RNF-10 (Incidencias):** Seguimiento automatizado de fallas y solicitudes.
- **RNF-11 (Pruebas QA):** Suite de pruebas unitarias e integración automatizadas.
- **RNF-12 (CI/CD):** Pipeline de entrega continua.
- **RNF-13 (Documentación):** Manuales técnicos en línea.
- **RNF-14 (Comunicación):** Canales integrados de coordinación.
- **RNF-15 (Despliegue Rápido):** Levantamiento total con Docker Compose en < 5 minutos.
- **RNF-16 (Control de Calidad):** Aseguramiento de satisfacción del usuario final.
"""
rev_alcance = """# Registro de Revisión del Alcance

**Proyecto:** MiniApp Edutech Casablanca
**Fecha:** 2026-12-13
**Revisor:** Autorrevisión / Par del Programa

---
## Hallazgos y Decisiones

1. **Hallazgo 1 (Criterio 4 - Especificación de Errores):**
- *Observación:* Se requería definir de forma explícita el comportamiento ante consultas no encontradas.
- *Decisión:* Aceptado. Se estableció devolver fuentes vacías `[]` y un mensaje descriptivo en estado 200 OK.

2. **Hallazgo 2 (Criterio 5 - Control de Tiempos e Hitos):**
- *Observación:* La estimación por hitos debía contemplar margen para pruebas multicontenedor.
- *Decisión:* Aceptado. Se ajustó el presupuesto temporal garantizando el cumplimiento por hitos.
"""
reg_pruebas = """# Registro de Pruebas de la API REST

**Servicio Probado:** Backend API (http://127.0.0.1:8000) e Interfaz Web (http://127.0.0.1:8080)
**Fecha:** 2026-12-13
**Estado General:** 8 de 8 Casos Cumplidos (100% PASA)
---
## Matriz de Evidencia de Pruebas
| ID | Tipo | Descripción | Endpoint / Petición | Código Esperado | Código Obtenido | Estado |
|---|---|---|---|---|---|---|
| V-01 | Válido | Consulta especialidades del liceo | POST /consultas | 200 OK | 200 OK | PASA |
| V-02 | Válido | Consulta oferta SENCE | POST /consultas | 200 OK | 200 OK | PASA |
| V-03 | Válido | Salud de la API interna | GET /salud (8000) | 200 OK | 200 OK | PASA |
| V-04 | Válido | Salud de la Interfaz Web | GET /salud (8080) | 200 OK | 200 OK | PASA |
| I-01 | Inválido | Campo pregunta ausente | POST /consultas | 422 | 422 | PASA |
| I-02 | Inválido | Pregunta vacía | POST /consultas | 422 | 422 | PASA |
| I-03 | Inválido | Método HTTP no permitido | GET /consultas | 405 | 405 | PASA |
| I-04 | Inválido | Ruta inexistente | GET /inexistente | 404 | 404 |
"""

ver_cruzada = """# Acta de Verificación Cruzada del Despliegue

**Proyecto:** MiniApp Edutech Casablanca
**Fecha de Verificación:** 2026-12-13
**Entorno:** Docker &amp; Docker Compose

---

## Criterios de Evaluación

- **VC-1 (Clonación y Construcción Limpia):** **PASA** - La imagen se construye en cualquier entorno mediante Dockerfile sin dependencias absolutas.
- **VC-2 (Configuración de Entorno):** **PASA** - `.env.example` lista GEMINI_API_KEY, GROQ_API_KEY y ENTORNO sin exponer credenciales.
- **VC-3 (Orquestación Unificada):** **PASA** - La pila completa levanta mediante `docker compose up -d --build`.
- **VC-4 (Salud y Conectividad):** **PASA** - Servicios `api` (puerto 8000) e `interfaz` (puerto 8080) en estado saludable.
- **VC-5 (Proxy HTTP e Intermediación):** **PASA** - La interfaz web reenvía preguntas a la red interna y retorna JSON estructurado.
- **VC-6 (Apagado Limpio y Seguridad):** **PASA** - `docker compose down` detiene contenedores limpiamente. Archivo `.env` excluido en `.gitignore`.
"""

# 2. README.md dedicado exclusivamente al GATE 3 (Con las 6 secciones exactas requeridas por el validador)
README_GATE3 = """#  MANUAL DE DESPLIEGUE Y OPERACIÓN - GATE 3 / MÓDULO 3 
## Proyecto: `miniappedtech_rural` / `MiniApp Edutech Casablanca` 
**Alumno:** José Carlos Rojas 
**Programa:** Especialización en IA Generativa - Accenture / SkillNest 
*(Nota: Para revisar la arquitectura RAG, observabilidad con trace_id y seguridad defensiva 
del Gate 2, consultar el archivo [`README_GATE2.md`](./README_GATE2.md)).* 

--- 

## Requisitos 
- Docker y Docker Compose instalados (`docker compose version`). 
- Puertos `8000` (Backend API) y `8080` (Interfaz Web) disponibles. 
- Clave de API configurada (`GROQ_API_KEY` o `GEMINI_API_KEY`). 

## Configuración 
1. Copia la plantilla de variables de entorno: 
```powershell
cp .env.example .env
```
"""

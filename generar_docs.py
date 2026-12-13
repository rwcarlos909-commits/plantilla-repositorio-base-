import os

docs_dir = "docs"
os.makedirs(docs_dir, exist_ok=True)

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
| I-04 | Inválido | Ruta inexistente | GET /inexistente | 404 | 404 | PASA |
"""

ver_cruzada = """# Acta de Verificación Cruzada del Despliegue

**Proyecto:** MiniApp Edutech Casablanca
**Fecha de Verificación:** 2026-12-13
**Entorno:** Docker &amp; Docker Compose

---

## Criterios de Evaluación

- **VC-1 (Clonación y Construcción Limpia):** * *PASA** - La imagen se construye en cualquier entorno mediante Dockerfile sin dependencias absolutas.
- **VC-2 (Configuración de Entorno):** **PASA** - `.env.example` lista GEMINI_API_KEY, GROQ_API_KEY y ENTORNO sin exponer credenciales.
- **VC-3 (Orquestación Unificada):** **PASA** - La pila completa levanta mediante `docker compose up -d --build`.
- **VC-4 (Salud y Conectividad):** **PASA** - Servicios `api` (puerto 8000) e `interfaz` (puerto 8080) en estado saludable.
- **VC-5 (Proxy HTTP e Intermediación):** **PASA** - La interfaz web reenvía preguntas a la red interna y retorna JSON estructurado.
- **VC-6 (Apagado Limpio y Seguridad):** **PASA** - `docker compose down` detiene contenedores limpiamente. Archivo `.env` excluido en `.gitignore`.
"""

readme_master = """#  DOCUMENTACIÓN OFICIAL Y MANUAL DEL REPOSITORIO 
## Proyecto: `miniappedtech_rural` / `MiniApp Edutech Casablanca` 
 **Alumno:** José Carlos Rojas Walter
 **Programa:** Especialización en IA Generativa - Accenture / SkillNest 
 **Módulo:** Módulo 2 (Gate 2: RAG, Observabilidad y Seguridad) y Módulo 3 (Bloques 33 a 38: FastAPI, QA y Docker Compose) 
 
 --- 
 
 ##  1. Descripción General del Proyecto 
 `miniappedtech_rural` / **MiniApp Edutech Casablanca** es un copiloto de inteligencia artificial diseñado para la 
 asistencia territorial y orientación educativa comunal en Casablanca, Chile. Su objetivo es democratizar el acceso 
 a oportunidades de formación (especialidades Liceo Manuel de Salas, cursos SENCE), financiamiento de emprendimientos (FOSIS) y 
 ofertas de empleo local acotadas a comunas rurales. 
 
 El proyecto integra: 
 
 1. **RAG &amp; Seguridad Defensiva (Gate 2)**: Observabilidad con `trace_id`, gobernanza PII, 3 capas anti-inyección de prompts, 
 versionado de prompts SHA-256 y supervisión humana (*Human-in-the-Loop*). 
 2. **Arquitectura de Servicios & Despliegue (Bloques 33 al 38)**: Backend API REST expuesto con FastAPI, interfaz web de usuario 
 en tiempo real, matriz de pruebas de QA automatizada y orquestación multicontenedor con Docker Compose. 
 
 --- 
 
##  2. Arquitectura y Estructura del Repositorio 

```text 
plantilla-repositorio-base/ 

├── README.md # Documentación Maestra Oficial del Repositorio (Gate 2 + Bloques 33-38) 
├── README_GATE2.md # Documentación del hito Módulo 2 - Gate 2 
├── compose.yaml # Orquestación multicontenedor Docker Compose (api + interfaz) 
├── Dockerfile # Receta de construcción de imagen de la API Backend 
├── .env.example # Plantilla de variables de entorno (sin secretos) 
├── .gitignore # Exclusión de credenciales (.env), entornos (venv/) y temporales 
├── casos.py # Matriz de casos de prueba unitarios e integración QA 
├── generar_docs.py # Script generador de la documentación de entrega 
├── decision.py # Script de cálculo de costo/complejidad (RAG vs Fine-Tuning) 
├── decision_personalizacion.md # Estudio comparativo RAG vs Fine-Tuning (Bloque 30) 
├── logs_ejecucion.json # Archivo append-only de logs JSON estructurados con trace_id 
├── interfaz/ # Microservicio de Interfaz Web de Usuario (Puerto 8080) 
│ 
├── Dockerfile # Receta de contenedor para la interfaz visual 
│ 
└── main.py # Aplicación FastAPI con proxy HTTP hacia la API interna 
├── src/ # Código fuente principal de la aplicación RAG 
│
├── main.py # Integración con Groq API y procesamiento de consultas 
│ 
├── observabilidad.py # Observabilidad, trace_id, JSON logs y 3 capas anti-inyección 
│ 
└── versionado_y_riesgos.py # Versionado SHA-256, difflib, supervisión humana y matriz de riesgos 
├── tests/ # Suite de pruebas automatizadas 
│ 
└── test_gate2.py # Pruebas pytest de Criterios No Compensables (Gate 2) 
└── docs/ # Documentación formal de diseño, QA y despliegue 
├── ficha_diseno_funcional.md # Ficha técnica de 5 secciones (Bloque 34) 
├── diagrama_arquitectura.png # Diagrama visual de componentes y flujo de datos 
├── revision_alcance.md # Registro de hallazgos y decisiones de revisión cruzada (Bloque 34) 
├── registro_pruebas.md # Matriz de evidencia de pruebas de la API (Bloque 36) 
# Acta de verificación cruzada del despliegue Docker (Bloque 38)
└── verificacion_cruzada.md
"""

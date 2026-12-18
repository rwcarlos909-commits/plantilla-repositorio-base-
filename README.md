# Miniaplicación IA — Asistente de Orientación Técnica Territorial (Casablanca y V Región)

**Alumno:** José Carlos Rojas Walter 
**Programa:** Bootcamp Especialización en IA Generativa — Accenture / SkillNest 
**Módulo:** Módulo 3 — Transferencia Técnica, Gobernanza, Seguridad y QA de Proyectos IA (Gate 3) 

--- 

## 1. Descripción inicial 

### 1.1. Diagnóstico de Negocio y Trasfondo Nacional 
Existe una **desconexión estructural y un desfase temporal a nivel nacional en Chile** entre la oferta formativa/educativa 
(cursos SENCE, becas FOSIS, especialidades TP) y las calificaciones reales que demandan las empresas e industrias en los territorios [2, 3]. 
Esta brecha afecta especialmente a jóvenes y trabajadores de zonas rurales e interiores (comunas como Casablanca, Quintay y Lagunillas), quienes enfrentan baja conectividad y escasa visibilidad de las oportunidades locales [6, 8]. A nivel municipal, la Oficina Municipal de la Juventud y la OMIL de Casablanca atienden mensualmente cerca de **320 consultas**, destinando hasta **15 minutos por usuario** en búsquedas manuales fragmentadas sobre carpetas y PDFs [1, 2]. `miniappedtech_rural` intenta resuelver en parte este problema mediante un copiloto RAG de alta eficiencia que centraliza la oferta laboral y de capacitación, entregando respuestas citadas y verificables en **menos de 4 segundos (SLA p90)** [5, 9]. 

--- 

## 2. Requisitos 

- **Python:** 3.10 o superior (recomendado Python 3.12). 
- **Control de Versiones:** Git. 
- **Entorno Virtual:** `venv` o `conda`. 
- **Variables de Entorno:** API Keys válidas de Google Gemini (`GEMINI_API_KEY`) y/o Groq (`GROQ_API_KEY`). 
- **Sistema Operativo:** Windows (PowerShell), Linux o macOS. 

--- 

## 3. Instalación 

Sigue estos pasos en la terminal para clonar, preparar el entorno e instalar dependencias: 

```bash
# 1. Clonar el repositorio 
git clone https://github.com/rwcarlos909-commits/plantilla-repositorio-base-.git cd plantilla-repositorio-base- 

# 2. Crear entorno virtual 
python -m venv venv 

# 3. Activar entorno virtual 
# En Windows (PowerShell): 
venv\Scripts\activate 
# En Linux/macOS: s
ource venv/bin/activate

# 4. Instalar dependencias 
pip install -r requirements.txt

```

---


## 4. Configuración 
Crea tu archivo `.env` copiando la plantilla `.env.example`: 
```bash 
cp .env.example .env
```

--- 

## 5. Cómo arrancar Para iniciar el servidor de desarrollo de la API REST con FastAPI y Uvicorn en el puerto 8000: 

```bash 
uvicorn api:app --reload --port 8000
```
--- 

## 6. Cómo comprobar En una segunda terminal (con la API en ejecución), ejecuta los comandos para verificar la salud del servicio y realizar una consulta de prueba:

```bash
 # 1. Comprobación de salud (Healthcheck HTTP 200): 
 python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:8000/').read().decode())" 
 
 # 2. Consulta de prueba a la API REST: 
 curl -X POST "http://localhost:8000/consultas" \ 
 -H "Content-Type: application/json" \ 
 -d '{"pregunta": "¿Qué cursos SENCE hay para jóvenes en Casablanca?"}'

 ```
---

## 7. Pruebas

Ejecución de la suite de calidad, seguridad y evaluación cuantitativa:

```bash
# 1. Suite PyTest para Criterios No Compensables (Gate 2):
python -m pytest tests/test_gate2.py -v

# 2. Verificación de mitigaciones de seguridad defensiva (RIE-1 a RIE-6):
python verificar_riesgos.py

# 3. Evaluación cuantitativa de Retriever (Precision@k, Recall@k y F1-Score):
python evaluacion_recuperacion.py

```

---

## 8. Decisiones técnicas

### 8.1. Arquitectura RAG vs Fine-Tuning

- **Eficiencia y Cero Costo de Re-entrenamiento:** Se seleccionó **RAG (Retrieval-Augmented Generation)** sobre ChromaDB para permitir la actualización continua del corpus documental comunal a costo cero de re-entrenamiento, evitando Fine-Tuning costoso en GPUs y garantizando respuestas fundamentadas con citas.

### 8.2. Gobernanza y Seguridad Defensiva de 3 Capas

- **Capa 1 (Separación de Roles):** `SystemMessage` inviolable acotado al dominio de la V Región.
- **Capa 2 (Delimitación XML):** Encapsulamiento del contexto recuperado dentro de etiquetas `
- **Capa 3 (Filtro Regex Defensivo):** Sanitización en `servicio/seguridad.py` contra inyecciones SQL, XSS y DAN.
- **Trazabilidad y PII (`trace_id`):** `contextvars.ContextVar` + UUIDv4 con formateador `JsonFormatter` que registra métricas sin exponer PII ni preguntas crudas en logs. 
- **Supervisión Humana (HITL):** Pausa activa mediante `evaluar_accion_alto_riesgo` en `src/versionado_y_riesgos.py` ante postulaciones o envíos de datos.

--- 

## 9. Limitaciones conocidas

- **LIM-01 (Actualización Vectorial Manual):** La re-indexación de nuevos documentos en ChromaDB (`vectorstore/`) 
se realiza actualmente mediante scripts manuales. 
- **LIM-02 (Fallback Multi-modelo en Desarrollo):** La conmutación dinámica entre proveedores LLM (Groq / Gemini) ante fallas de red se encuentra en fase de desarrollo. 
- **LIM-03 (Sensibilidad a Latencia Externa):** El SLA de <4s está supeditado a la estabilidad y latencia de respuesta de las APIs externas de inferencia.

--- 

## 10. Estructura del repositorio ```text 
plantilla-repositorio-base/ 
├── README.md # Documentación técnica principal 
├── README_GATE2.md # Registro histórico Módulo 2 
├── decision_personalizacion.md # Evaluación cuantitativa RAG vs Fine-Tuning 
├── evaluacion_recuperacion.py # Evaluador de Precision@k, Recall@k y F1-Score 
├── verificar_riesgos.py # Verificador de mitigaciones de seguridad RIE-1 a RIE-6 
├── logs_ejecucion.json # Registro estructurado append-only con trace_id 
├── api.py # API REST en FastAPI (Puerto 8000) 
├── requirements.txt # Lista de dependencias de Python 
├── .env.example # Plantilla de variables de entorno 
├── servicio/ 
│ └── seguridad.py # Capa 1 de validación y sanitización defensiva 
├── src/ 
│ ├── main.py # Punto de entrada principal a Groq/Gemini LLM 
│ ├── observabilidad.py # trace_id, JsonFormatter y armado seguro de prompts 
│ └── versionado_y_riesgos.py # Auditoría SHA-256 de prompts y control HITL 
└── tests/ 
    └── test_gate2.py # Pruebas PyTest de Criterios No Compensables

--- 

## 11. Problemas frecuentes

- **Puerto 8000 ocupado:** Si el puerto 8000 está en uso por otro proceso, inicia Uvicorn en un puerto alternativo: `uvicorn api:app --reload --port 8001\`. 
- **Falta de API Key (`SystemExit`):** Asegúrate de haber copiado `.env.example` a `.env` y configurado tu clave `GEMINI_API_KEY` o `GROQ_API_KEY`. 
- **Error `ModuleNotFoundError`:** Activa el entorno virtual (`venv`) e instala los paquetes requeridos mediante `pip install -r requirements.txt`.


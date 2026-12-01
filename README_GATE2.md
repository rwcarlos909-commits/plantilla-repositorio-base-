## Proyecto: `miniappedtech_rural` (miniapp educacion tecnica chile rural)

**Alumno:** José Carlos Rojas Walter
**Programa:** Bootcamp Especialización en IA Generativa - Accenture / SkillNest  
**Módulo:** Módulo 2 - Desarrollo, Observabilidad, Seguridad y Gobernanza de RAG (Hasta Gate 2)

---

## 📌 1. Descripción General del Proyecto

`miniappedtech_rural` es un copiloto de inteligencia artificial diseñado para la asistencia territorial rural en Chile. Su objetivo es democratizar el acceso a oportunidades de formación (becas SENCE), financiamiento de emprendimientos (FOSIS) y ofertas de empleo local acotadas a comunas rurales.

En esta fase del proyecto (Módulo 2 - Gate 2), la arquitectura ha sido instrumentada con **estándares industriales de observabilidad, seguridad defensiva de 3 capas, versionado criptográfico de prompts, gobernanza de datos personales (PII) y supervisión humana activa (*Human-in-the-Loop*)**.

---

## 📂 2. Arquitectura del Repositorio Reorganizado

El proyecto sigue una estructura modular limpia y escalable:

```
plantilla-repositorio-base/
├── README.md                      # README principal del proyecto (Módulo 1)
├── README_GATE2.md                # Documentación exclusiva Módulo 2 - Gate 2
├── decision_personalizacion.md    # Justificación cuantitativa de RAG vs Fine-Tuning (Bloque 30)
├── decision.py                    # Script de cálculo de costo/complejidad de personalización
├── logs_ejecucion.json            # Archivo append-only de logs JSON estructurados con trace_id
├── src/                           # Código fuente principal de la aplicación
│   ├── main.py                    # Punto de entrada principal e integración Groq API
│   ├── observabilidad.py          # Observabilidad, trace_id, JSON logs y 3 capas anti-inyección (Bloque 31)
│   ├── versionado_y_riesgos.py    # Versionado SHA-256, difflib, supervisión humana y matriz de riesgos (Bloque 32)
│   └── consumir_groq.py           # Cliente refactorizado de la API de Groq
├── tests/                         # Suite de pruebas automatizadas
│   └── test_gate2.py              # Pruebas unitarias pytest de Criterios No Compensables (Gate 2)
├── data/                          # Datasets y bases de conocimiento vectoriales
└── scripts/                       # Scripts auxiliares de mantenimiento y ordenamiento

```

---

## 🚀 3. Hitos Técnicos Desarrollados (Bloques 29 al 32)

### 📊 **Bloque 29 y 30: Estrategia y Decisión de Personalización**

* **Evaluación de Técnicas**: Comparación cuantitativa entre Prompt Engineering, RAG, Fine-Tuning (FT) y PEFT/LoRA.
* **Resultado**: RAG fue seleccionado como la estrategia óptima debido a su nulo costo de entrenamiento, capacidad de actualización diaria del corpus territorial y prevención estricta de alucinaciones mediante citas de origen.
* **Entregable**: Script `decision.py` y documento `decision_personalizacion.md`.

### 🛡️ **Bloque 31: Observabilidad, Trazabilidad y Seguridad Defensiva**

* **Correlación con `trace_id`**: Implementación de `contextvars.ContextVar` para asignar un identificador único (UUIDv4) por cada consulta entrante sin ensuciar la firma de las funciones.
* **Gobernanza de PII**: Formateador `JsonFormatter` que registra únicamente metadatos, latencias y longitudes de texto. **No se expone contenido sensible ni PII cruda en los logs**.
* **Defensa en Profundidad de 3 Capas contra Prompt Injection**:  
  1. **1ra Capa (Separación de Roles)**: `SystemMessage` inviolable con instrucciones de dominio.
  2. **2da Capa (Delimitación XML)**: Etiquetas explícitas <contexto_recuperado> dentro de HumanMessage.
  3. **3ra Capa (Filtro Regex): Sanintizacion y descarte temprano de documentos con patrones de ataque conocidos.

  ### **Bloque 32: Versionado de Prompts, Supervisión Humana y Riesgos**

* **Versionado de Prompts**: Generación de huellas criptográficas SHA-256 (`hashlib`) y auditoría de diferencias de líneas (`difflib`) entre versiones.
* **Supervisión Humana (*Human-in-the-Loop*)**: Implementación del contrato de pausa activa mediante la función `evaluar_accion_alto_riesgo`. El sistema congela la ejecución en estado `PAUSADO` ante acciones críticas (postulaciones a becas/empleos) hasta recibir confirmación explícita de un operador humano.
* **Matriz de Riesgos Ponderada**: Identificación de los 5 principales riesgos evaluados por Probabilidad × Impacto, priorizando los riesgos **CRÍTICOS** (≥15 pts) y **ALTOS** (≥9 pts) con sus respectivas mitigaciones en código.



  ## 4\. Checklist de Criterios No Compensables (Gate 2)

| Criterio No Compensable                          | Estado         | Implementación en Código                                     |
| ------------------------------------------------ | -------------- | ------------------------------------------------------------ |
| **1\. Pipeline RAG de punta a punta**            | ✅ **APROBADO** | `src/observabilidad.py` (`procesar_consulta_con_traza`)      |
| **2\. Citas explícitas de fuente en respuestas** | ✅ **APROBADO** | `src/observabilidad.py` (`armar_mensajes_seguros` con XML)   |
| **3\. Gobernanza PII en logs (`trace_id`)**      | ✅ **APROBADO** | `src/observabilidad.py` (`JsonFormatter` \+ `contextvars`)   |
| **4\. Punto de supervisión humana ejecutable**   | ✅ **APROBADO** | `src/versionado_y_riesgos.py` (`evaluar_accion_alto_riesgo`) |

---

## 🧪 5\. Guía de Ejecución y Validación Automatizada

### **Verificación de Pruebas Automatizadas con Pytest**

Para ejecutar la validación automatizada de los 4 criterios no compensables, ejecuta en PowerShell:

```
python -m pytest tests/test_gate2.py -v

```

*(Resultado esperado: 4 de 4 pruebas aprobadas `PASSED`).*

### **Verificación de Módulos Individuales**

* **Módulo de Observabilidad y Seguridad (Bloque 31):**  
```  
python src/observabilidad.py  
```
* **Módulo de Versionado, Supervisión Humana y Riesgos (Bloque 32):**  
```  
python src/versionado_y_riesgos.py  
```
* **Punto de Entrada Principal (Groq API):**  
```  
python src/main.py  
```

---

## 📜 6. Historial de Control de Versiones (Git)

* `commit -m "reorganiza arquitectura modular en src, tests, data y entrega Core Bloque 30"`
* `commit -m "instrumenta observabilidad con trace_id, json logs y filtro anti-inyeccion"`
* `commit -m "completa observabilidad, versionado de prompts, supervisión humana y matriz de riesgos Bloques 31 y 32"`
* `commit -m "agrega suite de validacion automatica de criterios no compensables Gate 2"`

```mermaid
flowchart TD
%% ------------------------------------------------------------------ 
%% ETAPA 1: ENTRADA Y OBSERVABILIDAD %% ------------------------------------------------------------------ 
subgraph E1 ["1. Entrada & Observabilidad"]

A[" Ciudadano / Usuario"] --> B[" Recepción de Consulta en Casablanca"] 
B --> C[" Generar trace_id Único<br/>contextvars + UUIDv4"] 
C --> D[" Logging JSON Estructurado<br/>Gobernanza PII: Solo Métricas y Longitud"] 
end 
%% ------------------------------------------------------------------ 
%% ETAPA 2: RECUPERACIÓN Y FILTRO DE SEGURIDAD DEFENSIVO 
%% ------------------------------------------------------------------ 
subgraph E2 ["2. Búsqueda Vectorial & Seguridad 3 Capas"]

D --> E[" ChromaDB: Búsqueda Vectorial<br/>Becas SENCE / FOSIS Casablanca"] 
E --> F{" Capa 3: Filtro Regex<br/>¿Documento con Inyección?"} 
F -- "Sí: Patrón Sospechoso" --> G[" Descartar Documento<br/>Log Warning con trace_id"] 
F -- "No: Documento Válido" --> H[" Documentos Limpios Confiables"] 
end 
%% ------------------------------------------------------------------ 
%% ETAPA 3: PROMPT DEFENDIDO Y CONSUMO LLM 
%% ------------------------------------------------------------------ 
subgraph E3 ["3. Prompts Defendidos & Generación"]

H --> I[" Ensamblar Prompt Defensivo"] 
I --> J["1ra Capa: SystemMessage Inviolable"] 
I --> K["2da Capa: HumanMessage con contexto<br/>recuperado"] 
J --> L[" Consulta a Groq API / LLM"] 
K --> L
L --> M[" Auditoría Consumo Tokens<br/>usage_metadata + trace_id"] 
M --> N[" Respuesta Fundamentada con Citas"] 
end 
%% ------------------------------------------------------------------ 
%% ETAPA 4: EVALUACIÓN DE RIESGO Y SUPERVISIÓN HUMANA 
%% ------------------------------------------------------------------ 
subgraph E4 ["4. Supervisión Humana - Human in the Loop"]

N --> O{" ¿Acción de Alto Riesgo?<br/>Postulación / Envío Datos"} 
O -- "No: Consulta Factual" --> P[" Entregar Respuesta al Usuario"] 
O -- "Sí: Postulación/Beca" --> Q[" interrupt(): Congelar Flujo<br/>Estado PAUSADO"] 
Q --> R{" Operador / Usuario<br/>¿Autoriza el Envío?"} 
R -- "No / Rechaza" --> S[" Estado RECHAZADO<br/>Acción Cancelada"] 
R -- "Sí / Aprueba" --> T[" Estado EJECUTADO<br/>Formulario Oficial Enviado"]
end 

%% ------------------------------------------------------------------ 
%% ESTILOS VISUALES 
%% ------------------------------------------------------------------ 

style C fill:#1e293b,stroke:#38bdf8,color:#fff 
style D fill:#1e293b,stroke:#38bdf8,color:#fff 
style F fill:#451a03,stroke:#f97316,color:#fff 
style G fill:#7f1d1d,stroke:#ef4444,color:#fff
style H fill:#14532d,stroke:#22c55e,color:#fff 
style Q fill:#78350f,stroke:#eab308,color:#fff 
style T fill:#14532d,stroke:#22c55e,color:#fff 
style S fill:#7f1d1d,stroke:#ef4444,color:#fff
```
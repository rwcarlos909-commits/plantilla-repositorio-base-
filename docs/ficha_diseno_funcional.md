# Ficha de Diseño Funcional 

## 1. Problema de negocio [COMPLETAR: quién tiene el problema, qué pasa hoy, 
# cuánto cuesta (estimación) y qué resultado se espera. Sin nombrar la solución.] 

### 1. Problema de Negocio y Diagnóstico Territorial

#### 1.1. Contexto Operativo y Cuello de Botella Local

El equipo de la Oficina Municipal de la Juventud y de la Oficina Municipal de Información Laboral (OMIL) de la comuna de Casablanca atiende mensualmente cerca de **320 consultas** presenciales y telefónicas de jóvenes en busca de orientación vocacional, cursos de capacitación y subsidios al empleo.

Actualmente, el personal orientador destina en promedio **15 minutos por usuario** realizando búsquedas manuales fragmentadas entre archivos PDF no centralizados, portales web gubernamentales y carpetas físicas. Esta dispersión documental genera demoras sustanciales en la atención y el riesgo constante de entregar información desactualizada sobre plazos, vigencias y requisitos de postulación.

#### 1.2. Diagnóstico Sistémico y Brecha Productivo-Formativa

Existe una **desconexión estructural y un desfase temporal** entre la oferta formativa/educativa disponible y las calificaciones reales que demandan las empresas e industrias del territorio. Esta problemática se enmarca en un contexto de transformación acelerada caracterizado por:

* **Revolución tecnológica e industrial:** Cambios constantes en los perfiles técnicos y competencias requeridas por el mercado.
* **Inestabilidad laboral y recambio generacional:** Exigen mecanismos ágiles para reconvertir y orientar el talento joven.
* **Desarticulación entre actores:** Necesidad social, estatal y empresarial de conectar la demanda de trabajo de la industria local con la oferta de educación, capacitación (ej. SENCE) y programas de emprendimiento (ej. FOSIS).

#### 1.3. Propuesta de Solución y Meta de Servicio (SLA)

Para resolver este cuello de botella, se requiere un copiloto de inteligencia artificial que permita a orientadores y usuarios en puntos comunitarios consultar de forma centralizada la oferta educativa, laboral y de subsidios, entregando respuestas precisas y verificables en **menos de 4 segundos**, acompañadas siempre de su documento de respaldo oficial.

#### 1.4. Escalabilidad y Replicabilidad Comunal

El servicio se concibe bajo una **arquitectura modular, escalable y replicable**. Aunque se despliega inicialmente para Casablanca, el modelo está diseñado para ser adaptado y transferido a cualquier otra comuna del país, integrando sus propias fuentes documentales, desafíos productivos, oportunidades de desarrollo y caracterizaciones territoriales específicas.


## 2. Requerimientos y alcance (MVP)

 ### 2.1. Requerimientos Funcionales (RF)

* **RF-01 (API REST e Intermediación de Consultas):** El usuario envía una consulta en lenguaje natural (texto) sobre cursos, especialidades TP, subsidios o empleos comunales a un endpoint de la API REST y recibe un objeto JSON estructurado con la respuesta procesada.

* **RF-02 (Citas Explícitas y Rutas de Acceso):** Cada respuesta generada incluye la cita explícita de la fuente documental pública (ej. Catálogo MINEDUC, Oferta SENCE Valparaíso, Registro OMIL Casablanca), incorporando la ruta de acceso o enlace directo a la fuente documental.

* **RF-03 (Filtrado y Priorización Territorial Local/Rural):** El servicio filtra y prioriza opciones según el perfil de vulnerabilidad (tramo RSH), edad y localidad del usuario (ej. Casablanca Centro, Quintay, Lagunillas). Se prioriza estrictamente la información de la comuna de residencia del usuario (fuentes laborales, perfil de especialistas, recursos comunales y oportunidades de empleo/formación local) antes de extender la búsqueda a la zona geográfica aledaña. El diseño responde a la realidad de usuarios rurales con baja conectividad y equipos de gama de entrada, utilizando datos de movilidad y transporte.

* **RF-04 (Mecanismo de Retroalimentación):** El sistema permite al usuario registrar una valoración de utilidad (*útil / no útil*) sobre la respuesta entregada.

* **RF-05 (Interfaz Web e Historial de Sesión):** Una interfaz gráfica web independiente almacena y despliega el historial completo de conversaciones guardadas durante la sesión activa.

* **RF-06 (Conexión y Extracción de Vacantes en Vivo):** El servicio se conecta en tiempo real (vía scraping o integración web) al portal nacional de empleos para extraer vacantes disponibles en tiempo real.


### Requerimientos no funcionales

### 2.2. Requerimientos No Funcionales (RNF)

* **RNF-01 (Latencia y SLA de Respuesta):** El endpoint de consulta procesa y responde la petición en menos de 4 segundos en al menos el 90% de las pruebas (percentil p90).

* **RNF-02 (Gobernanza PII y Privacidad en Logs):** Los archivos de registro (*logs*) no almacenan el texto completo de las preguntas ni datos personales sensibles (Nombres, RUT), registrando únicamente la longitud en caracteres, la localidad y el código de estado HTTP.

* **RNF-03 (Concurrencia de Carga):** El sistema es capaz de procesar al menos 1.000 consultas concurrentes sin degradación significativa en el tiempo de respuesta.

* **RNF-04 (Contenerización y Escalabilidad):** El servicio se despliega en contenedores Docker y mantiene compatibilidad de arquitectura para su orquestación y escalado en Kubernetes.

* **RNF-05 (Autenticación y Control de Acceso):** Integración con el protocolo OAuth 2.0 para la autenticación segura de usuarios internos y administradores.

* **RNF-06 (Observabilidad y Alertas):** Integración con sistemas de monitoreo en tiempo real para la detección temprana de fallas y degradación del rendimiento.

* **RNF-07 (Respaldos y Recuperación ante Desastres):** Almacenamiento en la nube para copias de seguridad automáticas y planes de recuperación.

* **RNF-08 (Analítica e Inteligencia de Negocio):** Integración con sistemas de analítica de datos para generar métricas de uso y reportes de gestión comunal.

* **RNF-09 (Control de Versiones):** Gestión integral del código fuente y documentación técnica mediante Git.

* **RNF-10 (Gestión de Incidencias y Mejoras):** Integración con herramientas de seguimiento de errores y solicitudes de cambio.

* **RNF-11 (Pruebas Automatizadas y QA):** Suite de pruebas unitarias e integración automatizadas para garantizar la estabilidad del software.

* **RNF-12 (Integración y Despliegue Continuo - CI/CD):** Pipelines automatizados para agilizar la entrega de nuevas versiones a producción.

* **RNF-13 (Documentación Técnica Accesible):** Repositorio de documentación en línea accesible para el equipo de desarrollo y soporte.

* **RNF-14 (Canales de Comunicación Interna):** Integración con herramientas de mensajería del equipo para coordinación operativa.

* **RNF-15 (Despliegue Rápido desde Cero):** El servicio completo se despliega desde cero en contenedores Docker en menos de 5 minutos siguiendo el `README.md`.

* **RNF-16 (Control de Calidad del Usuario Final):** Mecanismos de aseguramiento de calidad para maximizar la satisfacción del usuario.

### Alcance Imprescindible: RF-01, RF-02, RF-03 
Deseable: [RF-04] 
Fuera de alcance: [RF-05, RF-06]

## 3. Arquitectura de la solución 
[
* **Diagrama de Arquitectura**: `docs/diagrama_arquitectura.png`
* **Decisión 1 (Modelo)**: Inferencia de lenguaje generativo mediante API de Gemini, configurando la clave en el archivo 
de entorno `.env`.
* **Decisión 2 (Vector Store / Base de Datos)**: Colección persistida en la carpeta local `indice/` estructurada mediante 
la base vectorial Chroma y tablas auxiliares SQLite para metadatos comunales (código comunal 5102).
* **Decisión 3 (Orquestador)**: Cadena RAG híbrida construida en Python que combina búsqueda semántica por similitud con 
filtro metadata por localidad y tramo RSH.
* **Decisión 4 (Exposición)**: Servicio REST desarrollado con FastAPI expuesto en el puerto 8000.
* **Decisión 5 (Empaquetado)**: Imagen de contenedor Docker basada en Python 3.14-slim con volumen montado para la base local
 y usuario sin privilegios.
]


## 4. Criterios de aceptación 
[
* **CA-01 (RF-01)**: Al enviar un POST a `/consultas` con la pregunta "¿Qué cursos SENCE hay para jóvenes en Casablanca?", 
el servicio responde con código HTTP 200 y un JSON que contiene las llaves `respuesta`, `fuentes` y `estado`.

* **CA-02 (RF-02)**: Para la consulta sobre especialidades del Liceo Manuel de Salas, el campo `fuentes` retorna una lista 
que incluye el documento `Oferta_Educativa_Casablanca.pdf` o `Datos_Abiertos_MINEDUC_5102`.

* **CA-03 (RF-02 - Caso Negativo)**: Al consultar sobre un beneficio o carrera que no existe en el corpus (por ejemplo, "astrofísica en Quintay"), 
la respuesta indica explícitamente que no se encontró información en la base comunal y el arreglo de fuentes retorna vacío.

* **CA-04 (RF-03)**: Al enviar la pregunta definiendo la localidad "Quintay", el servicio añade en la respuesta las advertencias 
relativas al transporte o modalidad a distancia aplicables a ese sector rural.

* **CA-05 (RNF-01)**: En una ráfaga de 10 consultas de prueba, al menos 9 de ellas registran un tiempo de respuesta de extremo a extremo 
inferior a 4.0 segundos.

* **CA-06 (RNF-02)**: Al inspeccionar el archivo de log `logs/servicio.log` tras ejecutar 10 pruebas, no aparece ninguna cadena 
de texto coincidente con la pregunta original del usuario.

* **CA-07 (RNF-03)**: Ejecutar el comando `docker build` y `docker run` levanta el servicio operativo en el puerto 8000 en menos 
de 5 minutos en un entorno limpio.
]  

## 5. Plan de construcción por hitos 

[| Hito | Entregable Técnico                                                           | Requerimientos Cubiertos | Criterios de Aceptación | Horas    Estimadas |
| ---- | ---------------------------------------------------------------------------- | ------------------------ | ----------------------- | --------------- |
| H1   | Estructura base FastAPI y esquemas Pydantic en `servicio/`                   | RF-01                    | CA-01                   | 3 h             |
| H2   | Integración del motor RAG con base local `casablanca_rag.db` e índice Chroma | RF-02, RF-03             | CA-02, CA-03, CA-04     | 4 h             |
| H3   | Empaquetado en Docker con usuario no-root, HEALTHCHECK y `.dockerignore`     | RNF-03                   | CA-07                   | 3 h             |
| H4   | Pruebas de rendimiento, sanetizado de logs y gestión de `.env`               | RNF-01, RNF-02           | CA-05, CA-06            | 2 h             |
| H5   | Documentación en `README.md`, verificación de scripts y ensayo de defensa    | Todos                    | Matriz completa         | 4 h             |
*(Total de horas planificadas: 16 horas netas de desarrollo + 4 horas de margen).*]

 
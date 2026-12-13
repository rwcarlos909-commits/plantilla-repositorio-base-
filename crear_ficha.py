import os

RUTA = "docs/ficha_diseno_funcional.md"

ESQUELETO = """# Ficha de Diseño Funcional 

## 1. Problema de negocio [COMPLETAR: quién tiene el problema, qué pasa hoy, 
# cuánto cuesta (estimación) y qué resultado se espera. Sin nombrar la solución.] 

El equipo de la Oficina Municipal de Juventud y OMIL de Casablanca atiende mensualmente cerca de 320 consultas 
presenciales y telefónicas de jóvenes sobre orientación vocacional, capacitaciones y subsidios de empleo. 
Actualmente, los encargados dedican en promedio 15 minutos por usuario buscando manualmente entre archivos PDF no centralizados, 
sitios web gubernamentales y carpetas físicas, lo que genera demoras en la atención y respuestas desactualizadas sobre requisitos
y plazos. Se busca que cualquier orientador o joven en puntos comunitarios pueda obtener una respuesta precisa sobre la oferta educativa, 
laboral y de subsidios en menos de 4 segundos con su documento de respaldo.

## 2. Requerimientos y alcance (MVP)
 
### Requerimientos funcionales
 
- RF-01: [El usuario envía una consulta en lenguaje natural (texto) sobre cursos, especialidades TP, 
subsidios o empleos comunales a un endpoint de la API y recibe un objeto JSON estructurado con la respuesta.] 

- RF-02: [Cada respuesta generada incluye la cita explícita de la fuente documental pública 
(por ejemplo, Catálogo MINEDUC, Oferta SENCE Valparaíso, Registro OMIL Casablanca) Esta respuesta debe incluir la ruta de acceso al link de la fuente.] 

- RF-03: [El servicio filtra opciones según el perfil de vulnerabilidad (tramo RSH), edad, localidad del usuario, se prioriza la 
informacion de la comuna de residencia del usuario sobre todo, fuentes laborales tipo de especialistas, recursos de la comuna y o
portunidades de negocio, empleo y formacion , primero en su comuna o sector de origen o localidad rural especificada y luego a la zona 
geografica aledaña extendida, el servicio esta enfocado en los datos locales para ayudar al usuario local rural que no cuenta con buena 
conexion ni con equipos de alta gama](ej. Casablanca Centro, Quintay, Lagunillas) usando datos simulados de movilidad y transporte.]

- RF -04: [El sistema permite registrar una retroalimentación de utilidad (útil / no útil) sobre la respuesta entregada.]

- RF-05: [Una interfaz gráfica web independiente almacena y despliega el historial completo de conversaciones guardadas en la sesión]

- RF-06: [El servicio se conecta en tiempo real vía scraping web al portal nacional de empleos para extraer vacantes en vivo.]




### Requerimientos no funcionales

- RNF-01: [El endpoint de consulta procesa y responde la Petición en menos de 4 segundos en al menos 9 de cada 10 peticiones de prueba.]

- RNF-02: [Los archivos de registro (logs) de las peticiones no almacenan el texto completo de las preguntas ni datos personales sensibles 
(Nombres, RUT), registrando únicamente el conteo de caracteres, la localidad y el estado de la respuesta.]

- RNF-03: [El sistema debe ser capaz de procesar al menos 1000 consultas concurrentes sin degradación significativa del tiempo de respuesta.]
- RNF-04: [El sistema debe ser desplegado en un contenedor Docker y ser compatible con Kubernetes para escalabilidad.]
- RNF-05: [El sistema debe ser capaz de integrarse con un sistema de autenticación OAuth 2.0 para usuarios internos.]
- RNF-06: [El sistema debe ser capaz de integrarse con un sistema de monitoreo y alertas para detectar fallas y degradación del rendimiento.]
- RNF-07: [El sistema debe ser capaz de integrarse con un sistema de almacenamiento en la nube para respaldos y recuperación ante desastres.]
- RNF-08: [El sistema debe ser capaz de integrarse con un sistema de análisis de datos para generar reportes y métricas de uso.]
- RNF-09: [El sistema debe ser capaz de integrarse con un sistema de control de versiones para el código fuente y la documentación.]
- RNF-10: [El sistema debe ser capaz de integrarse con un sistema de gestión de incidencias para el seguimiento de problemas y solicitudes de mejora.]
- RNF-11: [El sistema debe ser capaz de integrarse con un sistema de pruebas automatizadas para garantizar la calidad del software.]
- RNF-12: [El sistema debe ser capaz de integrarse con un sistema de despliegue continuo para agilizar la entrega de nuevas versiones.]
- RNF-13: [El sistema debe ser capaz de integrarse con un sistema de documentación en línea para facilitar el acceso a la información.]
- RNF-14: [El sistema debe ser capaz de integrarse con un sistema de comunicación interna para coordinar el trabajo del equipo.]
- RNF-15: [El servicio completo se despliega desde cero en un contenedor Docker en menos de 5 minutos siguiendo las instrucciones del README.]
- RNF-16: [El sistema debe ser capaz de integrarse con un sistema de control de calidad para garantizar la satisfacción del usuario final.]


### Alcance Imprescindible: [RF-01, RF-02, RF-03, RF-04]
Deseable: [RF-04, RF-05, RF-06] 
Fuera de alcance: [RF-06]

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
# [| Hito | Entregable Técnico                                                           | Requerimientos Cubiertos | Criterios de Aceptación | Horas Estimadas |
| ---- | ---------------------------------------------------------------------------- | ------------------------ | ----------------------- | --------------- |
| H1   | Estructura base FastAPI y esquemas Pydantic en `servicio/`                   | RF-01                    | CA-01                   | 3 h             |
| H2   | Integración del motor RAG con base local `casablanca_rag.db` e índice Chroma | RF-02, RF-03             | CA-02, CA-03, CA-04     | 4 h             |
| H3   | Empaquetado en Docker con usuario no-root, HEALTHCHECK y `.dockerignore`     | RNF-03                   | CA-07                   | 3 h             |
| H4   | Pruebas de rendimiento, sanetizado de logs y gestión de `.env`               | RNF-01, RNF-02           | CA-05, CA-06            | 2 h             |
| H5   | Documentación en `README.md`, verificación de scripts y ensayo de defensa    | Todos                    | Matriz completa         | 4 h             |

*(Total de horas planificadas: 16 horas netas de desarrollo + 4 horas de margen).*]
#  """
if os.path.exists(RUTA):
    raise SystemExit(
        f"{RUTA} ya existe: no se sobrescribe para no perder tu trabajo.")

os.makedirs("docs", exist_ok=True)
with open(RUTA, "w", encoding="utf-8") as f:
    f.write(ESQUELETO)
print(f"Esqueleto creado en {RUTA}")

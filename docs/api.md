# Documentación Técnica de Endpoints — API REST (Gate 3 - Bloque 45)

Contrato técnico vivo y verificado para la integración con la Miniaplicación IA de Casablanca.

---

## Endpoint: `GET `

### 1. ¿Qué hace?
Verificación de estado de salud (Healthcheck) del servidor.

### 2. ¿Cómo se llama?
- **Método HTTP:** `GET`
- **Ruta URL:** ``

### 3. ¿Qué recibe?
No requiere parámetros ni cuerpo JSON en la petición (petición GET sin payload).

### 4. ¿Qué devuelve?
- **Código de éxito:** `200 OK`
Esquema de respuesta JSON:
```json
{
  "status": "OK",
  "mensaje": "Asistente de Orientación Técnica Territorial activo"
}
```

### 5. ¿Cómo se ve?
Ejemplo vivo de consumo mediante `curl`:
```bash
curl -X GET "http://localhost:8000"
```

### 6. ¿Qué hago si falla?
- **Código `500`:** Error interno del servidor si falla el arranque.
```json
{
  "detail": "Internal Server Error"
}
```

---

## Endpoint: `POST /consultas`

### 1. ¿Qué hace?
Consulta al copiloto RAG sobre oferta laboral y capacitaciones en Casablanca y la V Región.

### 2. ¿Cómo se llama?
- **Método HTTP:** `POST`
- **Ruta URL:** `/consultas`

### 3. ¿Qué recibe?
Cuerpo de la petición en formato `application/json`:
```json
{
  "pregunta": "¿Qué cursos SENCE hay disponibles para jóvenes en Casablanca?"
}
```

### 4. ¿Qué devuelve?
- **Código de éxito:** `200 OK`
Esquema de respuesta JSON:
```json
{
  "respuesta": "En Casablanca existen capacitaciones SENCE orientadas a competencias laborales...",
  "fuentes": [
    "SENCE_Casablanca_2026.pdf"
  ],
  "latencia_ms": 1250,
  "trace_id": "a1b2c3d4-e5f6-7890-1234-56789abcdef0"
}
```

### 5. ¿Cómo se ve?
Ejemplo vivo de consumo mediante `curl`:
```bash
curl -X POST "http://localhost:8000/consultas" \
 -H "Content-Type: application/json" \
 -d '{"pregunta": "¿Qué cursos SENCE hay disponibles para jóvenes en Casablanca?"}'
```

### 6. ¿Qué hago si falla?
- **Código `422`:** Error de validación (cuerpo JSON inválido o pregunta vacía).
```json
{
  "detail": [
    {
      "loc": [
        "body",
        "pregunta"
      ],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

---

- **Código `400`:** Rechazo por inyección o riesgo de seguridad (Capa 1).
```json
{
  "detail": "Consulta bloqueada por política de seguridad."
}
```

---

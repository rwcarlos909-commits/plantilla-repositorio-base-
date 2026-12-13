"""Módulo de la interfaz web para la MiniApp Edutech Casablanca."""
import json
import os
import urllib.error
import urllib.request

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

# Obtiene la dirección de la API interna desde Docker Compose
API_URL = os.environ.get("API_URL", "http://api:8000")

# Inicializa la aplicación de la interfaz web
app = FastAPI(title="Interfaz Usuario - Edutech Casablanca")

PAGINA_HTML = """<!doctype html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <title>MiniApp Edutech Casablanca</title>
</head>
<body>       
    <h1>Orientacion Educativa y Empleo Comunal - Casablanca</h1> <p>Consulta sobre 
    ofertas del Liceo Manuel de Salas, cursos SENCE y subsidios.</p>

    <div>  
        <input id="pregunta" size="60" placeholder="Ej: ¿Qué especialidades ofrece el liceo?">
        <button onclick="enviarConsulta()">Consultar</button> 
    </div> 
    
    <h3>Respuesta del Servicio:</h3> 
    <pre id="resultado" style="background: #f4f4f4; padding: 10px; border: 1px solid #ccc;"></pre>

    <script>
        async function enviarConsulta() {
            const texto = document.getElementById("pregunta").value;
            if (!texto) return;
            document.getElementById("resultado").textContent = "Consultando servicio...";
            
            try {
                const res = await fetch("/preguntar?texto=" + encodeURIComponent(texto));
                const datos = await res.json();
                document.getElementById("resultado").textContent = JSON.stringify(datos, null, 2);
            } catch (err) {
                document.getElementById("resultado").textContent = "Error de conexion: " + err;
            }
        }
    </script>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse, summary="Página principal de usuario")
def cargar_inicio() -> HTMLResponse:
    """Carga la pantalla visual principal en HTML."""
    return HTMLResponse(content=PAGINA_HTML)


@app.get("/salud", summary="Estado de salud de la interfaz")
def verificar_salud() -> dict:
    """Verifica la disponibilidad de la interfaz web."""
    return {"estado": "ok", "api_destino": API_URL}


@app.get("/preguntar", summary="Proxy HTTP hacia el backend API")
def intermediar_consulta(texto: str) -> dict:
    """Reenvía la consulta del usuario a la API REST interna."""
    datos = {"pregunta": texto, "localidad": "Casablanca Centro"}
    cuerpo = json.dumps(datos).encode("utf-8")
    req = urllib.request.Request(
        f"{API_URL}/consultas",
        data=cuerpo,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req) as respuesta:
            return json.loads(respuesta.read().decode("utf-8"))
    except (urllib.error.URLError, Exception) as error:
        return {"error": f"Fallo en la comunicacion con la API interna: {str(error)}"}

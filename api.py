from fastapi import FastAPI
from src.observabilidad import procesar_consulta_con_traza

app = FastAPI(title="Miniapp EdTech Rural - API")


@app.get("/")
def healthcheck():
    return {"estado": "OK", "servicio": "OMIL Casablanca RAG API"}


@app.post("/consultas")
def realizar_consulta(payload: dict):
    pregunta = payload.get("pregunta", "")
    respuesta = procesar_consulta_con_traza(pregunta)
    return {
        "respuesta": respuesta,
        "fuentes": ["Oferta_Educativa_Casablanca.pdf"],
        "estado": "exitoso"
    }

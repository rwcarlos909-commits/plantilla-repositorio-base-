from fastapi import FastAPI
from servicio.esquemas import ConsultaEdutech, RespuestaEdutech
from servicio.logica import procesar_consulta_edutech
from servicio.errores import registrar_manejadores_error

app = FastAPI(
    title="MiniApp Edutech - API Casablanca",
    version="0.2.0",
    description="Servicio REST con validaciones estrictas y manejo de errores."
)

# Registrar los capturadores globales de excepciones en la aplicación.
registrar_manejadores_error(app)


@app.get("/salud", tags=["sistema"], summary="Comprobar el estado del servicio")
def verificar_salud():
    return {"estado": "ok"}


@app.post(
    "/consultas",
    response_model=RespuestaEdutech,
    tags=["consultas"],
    summary="Procesar consulta de orientación vocacional"
)
def atender_consulta(consulta: ConsultaEdutech):
    return procesar_consulta_edutech(consulta)

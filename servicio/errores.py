import logging
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

# Configuración del registrador de logs interno
logger = logging.getLogger("servicio")

# Función auxiliar para formatear la respuesta JSON de error de manera uniforme.


def construir_respuesta_error(estado_http: int, codigo_interno: str, mensaje_usuario: str, **detalles_extra):
    cuerpo = {
        "codigo": codigo_interno,
        "mensaje": mensaje_usuario,
        **detalles_extra
    }
    return JSONResponse(status_code=estado_http, content=cuerpo)

# Capturador de errores de validación (HTTP 422).


async def manejador_entrada_invalida(peticion, excepcion: RequestValidationError):
    detalles_campos = []
    for err in excepcion.errors():
        # Extrae el nombre del campo omitiendo posiciones numéricas internas
        partes = [str(p) for p in err["loc"][1:] if isinstance(p, str)]
        detalles_campos.append({
            "campo": ".".join(partes) or "cuerpo",
            "problema": err["msg"]
        })
    return construir_respuesta_error(
        422,
        "entrada_invalida",
        "La petición enviada no cumple con las restricciones requeridas.",
        campos=detalles_campos
    )

# Capturador de errores HTTP genéricos (como HTTP 404 o 405).


async def manejador_error_http(peticion, excepcion: StarletteHTTPException):
    codigos_mapa = {404: "no_encontrado", 405: "metodo_no_permitido"}
    codigo = codigos_mapa.get(excepcion.status_code,
                              f"http_{excepcion.status_code}")
    return construir_respuesta_error(excepcion.status_code, codigo, str(excepcion.detail))

# Capturador de errores inesperados del servidor (HTTP 500).


async def manejador_error_interno(peticion, excepcion: Exception):
    # Registra el error real en los logs del servidor sin mostrárselo al usuario final.
    logger.error(
        f"Error no controlado en {peticion.method} {peticion.url.path}: {type(excepcion).__name__}")
    return construir_respuesta_error(500, "error_interno", "Ocurrió un error inesperado en el servidor.")

# Función que registra los tres manejadores dentro de la aplicación FastAPI.


def registrar_manejadores_error(app):
    app.add_exception_handler(RequestValidationError,
                              manejador_entrada_invalida)
    app.add_exception_handler(StarletteHTTPException, manejador_error_http)
    app.add_exception_handler(Exception, manejador_error_interno)

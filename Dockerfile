# 1. Imagen base oficial de Python con versión fija explícita (nunca usar 'latest') 
FROM python:3.11-slim

# 2. Variables de entorno de Python para optimizar la salida de logs y evitar archivos .pyc 
ENV PYTHONDONTWRITEBYTECODE=1  
ENV PYTHONUNBUFFERED=1 

# 3. Definir la carpeta de trabajo interna dentro del contenedor 
WORKDIR /app 

# 4. Copiar ÚNICAMENTE el archivo de requisitos de producción para aprovechar la caché de capas 
COPY requirements.txt . 

# 5. Instalar las dependencias de producción sin guardar caché de pip en la imagen 
RUN pip install --no-cache-dir -r requirements.txt 

# 6. Copiar la carpeta de código fuente del servicio en una capa posterior 
COPY servicio/ servicio/ 

# 7. Crear un usuario de sistema sin privilegios root y asignarle un UID fijo 
RUN useradd --create-home --uid 10001 appuser 

# 8. Cambiar el contexto de ejecución al usuario no-root 
USER appuser 

# 9. Declarar el puerto expuesto por el servicio para documentación 
EXPOSE 8000 

# 10. Comprobación periódica de estado de salud consultando el endpoint /salud 
HEALTHCHECK --interval=5s --timeout=3s --retries=3 \ 
  CMD python -c "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/salud')" 
  
# 11. Comando de inicio que ejecuta Uvicorn escuchando en la interfaz pública 0.0.0.0 
CMD ["uvicorn", "servicio.main:app", "--host", "0.0.0.0", "--port", "8000"]

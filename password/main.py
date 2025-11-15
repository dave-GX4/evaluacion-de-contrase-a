from fastapi import FastAPI
from password.infrastructure.routes import api_router

app = FastAPI(
    title="API de Evaluación de Contraseñas",
    description="Una API para analizar la fortaleza y seguridad de las contraseñas.",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Bienvenido a la API de Evaluación de Contraseñas. Visita /docs para la documentación."}
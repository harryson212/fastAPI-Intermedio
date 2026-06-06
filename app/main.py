from fastapi import FastAPI
from app.routes.user_routes import router

app = FastAPI(
    title="device_systems API",
    description="API REST para la gestión de usuarios del sistema device_systems",
    version="2.0.0",
    contact={"name": "device_systems Team"}
)

app.include_router(router)

@app.get("/")
def home():
    return {"mensaje": "device_systems API funcionando"}

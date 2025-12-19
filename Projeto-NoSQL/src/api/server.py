from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(
    title="CMDB - Impacto na Infraestrutura",
    version="1.0.0"
)

app.include_router(router)

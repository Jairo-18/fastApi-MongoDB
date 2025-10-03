from fastapi import FastAPI
from app.core.database import MongoDB
from app.core.config import settings
from app.routes.tarea_route import router as tarea_router

app = FastAPI(title=settings.APP_NAME)

@app.on_event("startup")
async def startup_db_client():
    await MongoDB.connect()

@app.on_event("shutdown")
async def shutdown_db_client():
    await MongoDB.close()

app.include_router(tarea_router)

@app.get("/")
async def root():
    return {"message": f"Bienvenido a {settings.APP_NAME}"}

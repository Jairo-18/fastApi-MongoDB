from fastapi import FastAPI
from app.core.config import settings
from app.core.database import mongo_tarea, mongo_supermercado
from app.routes.tarea_route import router as tarea_router

app = FastAPI(title=settings.APP_NAME)

@app.on_event("startup")
async def startup_db_client():
    await mongo_tarea.connect()
    await mongo_supermercado.connect()
    print("🚀 Bases de datos conectadas correctamente")


@app.on_event("shutdown")
async def shutdown_db_client():
    await mongo_tarea.close()
    await mongo_supermercado.close()
    print("🛑 Conexiones a bases de datos cerradas")

app.include_router(tarea_router, prefix="/api")


# @app.get("/")
# async def root():
#     return {"message": f"Bienvenido a {settings.APP_NAME}"}

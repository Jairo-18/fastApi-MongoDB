from typing import List
from fastapi import APIRouter, Depends
from app.controllers.tarea_controller import TareaController
from app.core.database import mongo_tarea, mongo_supermercado
from app.services.tarea_service import TareaService
from app.controllers.supermercado_controller import SupermercadoController
from app.services.supermercado_service import SupermercadoService

router = APIRouter(prefix="/tareas", tags=["Tareas"])

def get_tarea_controller():
    collection = mongo_tarea.get_collection("tarea")
    service = TareaService(collection)
    return TareaController(service)

def get_supermercado_controller():
    collection = mongo_supermercado.get_collection("ventas")
    service = SupermercadoService(collection)
    return SupermercadoController(service)

@router.get("/reporte", response_model=List[dict])
async def reporte_tareas(controller: TareaController = Depends(get_tarea_controller)):
    return await controller.get_reporte()

@router.get("/reporte-supermercado", response_model=List[dict])
async def reporte_supermercado(
    controller: SupermercadoController = Depends(get_supermercado_controller)
):
    return await controller.reporte_supermercado()

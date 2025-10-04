from typing import List
from fastapi import APIRouter, Depends
from app.controllers.tarea_controller import TareaController
from app.schemas.tarea_schema import TareaCreateDTO, TareaDTO
from app.core.database import MongoDB
from app.services.tarea_service import TareaService

router = APIRouter(prefix="/tareas", tags=["Tareas"])

def get_controller():
    collection = MongoDB.get_collection("tarea")
    service = TareaService(collection)
    return TareaController(service)

@router.post("/", response_model=TareaDTO)
async def create_tarea(tarea: TareaCreateDTO, controller: TareaController = Depends(get_controller)):
    return await controller.create_tarea(tarea)

@router.get("/", response_model=List[TareaDTO])
async def list_tareas(controller: TareaController = Depends(get_controller)):
    return await controller.get_tareas()

@router.get("/{tarea_id}", response_model=TareaDTO)
async def get_tarea(tarea_id: str, controller: TareaController = Depends(get_controller)):
    return await controller.get_tarea(tarea_id)

@router.get("/reporte", response_model=List[dict])
async def reporte_tareas(controller: TareaController = Depends(get_controller)):
    return await controller.get_reporte()

@router.put("/{tarea_id}", response_model=TareaDTO)
async def update_tarea(tarea_id: str, tarea: TareaDTO, controller: TareaController = Depends(get_controller)):
    return await controller.update_tarea(tarea_id, tarea.dict(exclude_unset=True))

@router.delete("/{tarea_id}")
async def delete_tarea(tarea_id: str, controller: TareaController = Depends(get_controller)):
    return await controller.delete_tarea(tarea_id)


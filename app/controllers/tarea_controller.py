from typing import List, Optional
from fastapi import HTTPException
from app.schemas.tarea_schema import TareaCreateDTO
from app.services.tarea_service import TareaService


class TareaController:
    def __init__(self, service: TareaService):
        self.service = service

    async def create_tarea(self, tarea_dto: TareaCreateDTO) -> dict:
        return await self.service.create_tarea(tarea_dto)

    async def get_tareas(self) -> List[dict]:
        return await self.service.get_tareas()

    async def get_tarea(self, tarea_id: str) -> Optional[dict]:
        tarea = await self.service.get_tarea_by_id(tarea_id)
        if not tarea:
            raise HTTPException(status_code=404, detail="Tarea no encontrada")
        return tarea

    async def update_tarea(self, tarea_id: str, update_data: dict) -> dict:
        tarea = await self.service.update_tarea(tarea_id, update_data)
        if not tarea:
            raise HTTPException(status_code=404, detail="Tarea no encontrada")
        return tarea

    async def delete_tarea(self, tarea_id: str) -> dict:
        deleted = await self.service.delete_tarea(tarea_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Tarea no encontrada")
        return {"message": "Tarea eliminada"}

    async def get_reporte(self) -> List[dict]:
        return await self.service.reporte_tareas()

from typing import List
from app.services.tarea_service import TareaService

class TareaController:
    def __init__(self, service: TareaService):
        self.service = service

    async def get_reporte(self) -> List[dict]:
        return await self.service.reporte_tareas()

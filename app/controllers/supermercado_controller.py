from typing import List

from app.services.supermercado_service import SupermercadoService

class SupermercadoController:
    def __init__(self, service: SupermercadoService):
        self.service = service

    async def reporte_supermercado(self) -> List[dict]:
        return await self.service.reporte_supermercado()

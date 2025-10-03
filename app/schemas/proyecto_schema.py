from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ProyectoDTO(BaseModel):
    nombre_proyecto: str
    fecha_inicio: datetime
    fecha_fin: datetime
    descripcion_proyecto: Optional[str] = None
    costo: float

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "nombre_proyecto": "TareasApp",
                "fecha_inicio": "2023-10-01T00:00:00",
                "fecha_fin": "2023-12-31T00:00:00",
                "descripcion_proyecto": "Aplicación para gestionar tareas",
                "costo": 1500.00,
            }
        }

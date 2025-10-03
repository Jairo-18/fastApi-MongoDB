from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class TareaDTO(BaseModel):
    id: Optional[int] = Field(None, alias="_id")
    nombre_tarea: str
    fecha_inicio: datetime
    fecha_fin: datetime
    id_proyecto: int
    id_responsable: int
    id_estado_tarea: int
    tiempo_ejecucion: Optional[int] = None

    class Config:
        orm_mode = True
        allow_population_by_field_name = True
        schema_extra = {
            "example": {
                "_id": 20,
                "nombre_tarea": "Tarea 20",
                "fecha_inicio": "2024-02-21T00:00:00",
                "fecha_fin": "2024-04-16T00:00:00",
                "id_proyecto": 7,
                "id_responsable": 1,
                "id_estado_tarea": 3,
                "tiempo_ejecucion": None
            }
        }

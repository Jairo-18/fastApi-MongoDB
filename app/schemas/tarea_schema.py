from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


# 🟢 Modelo principal (lo que devuelve la API)
class TareaDTO(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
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


# 🟡 DTO para creación (no se envía el id)
class TareaCreateDTO(BaseModel):
    nombre_tarea: str
    fecha_inicio: datetime
    fecha_fin: datetime
    id_proyecto: int
    id_responsable: int
    id_estado_tarea: int
    tiempo_ejecucion: Optional[int] = None

    class Config:
        schema_extra = {
            "example": {
                "nombre_tarea": "Nueva tarea",
                "fecha_inicio": "2024-05-01T00:00:00",
                "fecha_fin": "2024-05-10T00:00:00",
                "id_proyecto": 10,
                "id_responsable": 3,
                "id_estado_tarea": 1,
                "tiempo_ejecucion": 5
            }
        }


# 🔵 DTO para actualización (campos opcionales)
class TareaUpdateDTO(BaseModel):
    nombre_tarea: Optional[str] = None
    fecha_inicio: Optional[datetime] = None
    fecha_fin: Optional[datetime] = None
    id_proyecto: Optional[int] = None
    id_responsable: Optional[int] = None
    id_estado_tarea: Optional[int] = None
    tiempo_ejecucion: Optional[int] = None

    class Config:
        schema_extra = {
            "example": {
                "nombre_tarea": "Actualizar tarea",
                "fecha_fin": "2024-05-20T00:00:00",
                "id_estado_tarea": 2
            }
        }

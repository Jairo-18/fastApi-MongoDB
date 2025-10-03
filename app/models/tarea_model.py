from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TareaModel(BaseModel):
    _id: Optional[int]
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

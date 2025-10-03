from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class ProyectoModel(BaseModel):
    id: int = Field(..., alias="_id")
    nombre_proyecto: str
    fecha_inicio: datetime
    fecha_fin: datetime
    descripcion_proyecto: Optional[str] = None
    costo: float

    class Config:
        allow_population_by_field_name = True
        orm_mode = True

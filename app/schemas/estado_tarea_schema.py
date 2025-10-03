from pydantic import BaseModel


class EstadoTareaDTO(BaseModel):
    estado_tarea: str

    class Config:
        from_attributes = True
        json_schema_extra = {"example": {"id": 1, "estado_tarea": "Pendiente"}}

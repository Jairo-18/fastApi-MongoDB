from pydantic import BaseModel, Field


class EstadoTareaModel(BaseModel):
    id: int = Field(..., alias="_id")
    estado_tarea: str

    class Config:
        allow_population_by_field_name = True
        orm_mode = True

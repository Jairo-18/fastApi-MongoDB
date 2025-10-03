from pydantic import BaseModel, Field


class TipoDocumentoModel(BaseModel):
    id: int = Field(..., alias="_id")
    tipo_documento: str

    class Config:
        allow_population_by_field_name = True
        orm_mode = True

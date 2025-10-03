from pydantic import BaseModel


class TipoDocumentoDTO(BaseModel):
    tipo_documento: str

    class Config:
        from_attributes = True
        json_schema_extra = {"example": {"id": 1, "tipo_documento": "CC"}}

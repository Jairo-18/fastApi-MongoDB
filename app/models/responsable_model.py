from pydantic import BaseModel, Field, EmailStr

class ResponsableModel(BaseModel):
    id: int = Field(..., alias="_id")
    documento: int
    tipo_documento: int
    nombre_responsable: str
    apellido_responsable: str
    edad: int
    celular: str
    correo: EmailStr
    profesion: str
    cargo: str

    class Config:
        allow_population_by_field_name = True
        orm_mode = True

from pydantic import BaseModel, EmailStr

class ResponsableDTO(BaseModel):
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
        orm_mode = True
        schema_extra = {
            "example": {
                "id": 1,
                "documento": 12345678,
                "tipo_documento": 1,
                "nombre_responsable": "Juan",
                "apellido_responsable": "Pérez",
                "edad": 30,
                "celular": "3001234567",
                "correo": "juan@example.com",
                "profesion": "Ingeniero",
                "cargo": "Gerente de Proyecto",
            }
        }

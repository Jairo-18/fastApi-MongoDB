# app/core/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI Mongo App"
    MONGO_URI: str = "mongodb://localhost:27017"
    DB_NAME: str = "tarea"

    class Config:
        env_file = ".env"  # lee variables desde el archivo .env en la raíz

# Instancia global para usar en toda la app
settings = Settings()

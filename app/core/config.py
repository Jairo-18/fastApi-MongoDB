# app/core/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "FastAPI Mongo App"
    MONGO_URI: str = "mongodb://localhost:27017"
    DB_NAME: str = "tarea"

    APP_NAME2: str = "FastAPI Mongo App 2"
    MONGO_URI2: str = "mongodb://localhost:27017"
    DB_NAME2: str = "supermercado"

    class Config:
        env_file = ".env"

settings = Settings()

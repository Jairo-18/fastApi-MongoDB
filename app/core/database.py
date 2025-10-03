from typing import Optional, cast
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorCollection
from app.core.config import settings

class MongoDB:
    _client: Optional[AsyncIOMotorClient] = None
    _db_name: str = settings.DB_NAME

    @classmethod
    async def connect(cls) -> None:
        if cls._client is None:
            cls._client = AsyncIOMotorClient(settings.MONGO_URI)
            print("✅ Conectado a MongoDB")

    @classmethod
    async def close(cls) -> None:
        if cls._client:
            cls._client.close()
            cls._client = None
            print("❌ Conexión a MongoDB cerrada")

    @classmethod
    def get_collection(cls, collection_name: str) -> AsyncIOMotorCollection:
        if cls._client is None:
            raise RuntimeError(
                "❌ Base de datos no conectada. Llama a MongoDB.connect() primero."
            )

        client: AsyncIOMotorClient = cast(AsyncIOMotorClient, cls._client)
        return client.get_database(cls._db_name).get_collection(collection_name)

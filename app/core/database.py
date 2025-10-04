from typing import Optional, cast
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorCollection
from app.core.config import settings

class MongoDB:
    def __init__(self, uri: str, db_name: str):
        self._uri = uri
        self._db_name = db_name
        self._client: Optional[AsyncIOMotorClient] = None

    async def connect(self) -> None:
        if self._client is None:
            self._client = AsyncIOMotorClient(self._uri)
            print(f"✅ Conectado a MongoDB -> {self._db_name}")

    async def close(self) -> None:
        if self._client:
            self._client.close()
            self._client = None
            print(f"❌ Conexión cerrada -> {self._db_name}")

    def get_collection(self, collection_name: str) -> AsyncIOMotorCollection:
        if self._client is None:
            raise RuntimeError("❌ Base de datos no conectada. Llama a connect() primero.")
        client: AsyncIOMotorClient = cast(AsyncIOMotorClient, self._client)
        return client.get_database(self._db_name).get_collection(collection_name)

mongo_tarea = MongoDB(settings.MONGO_URI, settings.DB_NAME)
mongo_supermercado = MongoDB(settings.MONGO_URI2, settings.DB_NAME2)

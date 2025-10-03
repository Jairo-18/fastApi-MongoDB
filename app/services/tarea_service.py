from typing import List, Optional
from bson import ObjectId
from motor.motor_asyncio import AsyncIOMotorCollection
from app.schemas.tarea_schema import TareaDTO


class TareaService:
    def __init__(self, collection: AsyncIOMotorCollection):
        self.collection = collection

    async def create_tarea(self, tarea: TareaDTO) -> dict:
        tarea_dict = tarea.dict(exclude={"_id"})
        result = await self.collection.insert_one(tarea_dict)
        tarea_dict["_id"] = str(result.inserted_id)
        return tarea_dict

    async def get_tareas(self) -> List[dict]:
        pipeline = [
            {
                "$addFields": {
                    "_id": {"$toString": "$_id"}
                }
            }
        ]
        cursor = self.collection.aggregate(pipeline)
        return [t async for t in cursor]

    async def get_tarea_by_id(self, tarea_id: str) -> Optional[dict]:
        tarea = await self.collection.find_one({"_id": ObjectId(tarea_id)})
        if tarea:
            tarea["_id"] = str(tarea["_id"])
        return tarea

    async def update_tarea(self, tarea_id: str, update_data: dict) -> Optional[dict]:
        await self.collection.update_one({"_id": ObjectId(tarea_id)}, {"$set": update_data})
        return await self.get_tarea_by_id(tarea_id)

    async def delete_tarea(self, tarea_id: str) -> bool:
        result = await self.collection.delete_one({"_id": ObjectId(tarea_id)})
        return result.deleted_count > 0

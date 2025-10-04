from typing import List, Optional
from bson import ObjectId
from fastapi import HTTPException
from motor.motor_asyncio import AsyncIOMotorCollection
from app.schemas.tarea_schema import TareaCreateDTO

class TareaService:
    def __init__(self, collection: AsyncIOMotorCollection):
        self.collection = collection

    async def create_tarea(self, tarea: TareaCreateDTO) -> dict:
        tarea_dict = tarea.dict(exclude={"_id"})
        result = await self.collection.insert_one(tarea_dict)
        tarea_dict["_id"] = str(result.inserted_id)
        return tarea_dict

    async def get_tareas(self) -> List[dict]:
        cursor = self.collection.find()
        tareas = []
        async for t in cursor:
            t["_id"] = str(t["_id"])
            tareas.append(t)
        return tareas

    async def get_tarea_by_id(self, tarea_id: str) -> Optional[dict]:
        try:
            if ObjectId.is_valid(tarea_id):
                query_id = ObjectId(tarea_id)
            else:
                query_id = int(tarea_id)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail="ID inválido") from exc
        tarea = await self.collection.find_one({"_id": query_id})
        if tarea:
            tarea["_id"] = str(tarea["_id"])
        return tarea

    async def update_tarea(self, tarea_id: str, update_data: dict) -> Optional[dict]:
        try:
            # Convertimos el id a int (porque tus _id son enteros)
            tarea_id_int = int(tarea_id)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail="ID inválido") from exc

        await self.collection.update_one({"_id": tarea_id_int}, {"$set": update_data})
        return await self.get_tarea_by_id(tarea_id)

    async def delete_tarea(self, tarea_id: str) -> bool:
        try:
            tarea_id_int = int(tarea_id)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail="ID inválido") from exc

        result = await self.collection.delete_one({"_id": tarea_id_int})
        return result.deleted_count > 0

    async def reporte_tareas(self, estado_tarea_filtro: str = None) -> List[dict]: # type: ignore
        pipeline = []

        # -------------------------------
        # Match opcional para filtrar por estado
        # -------------------------------
        if estado_tarea_filtro:
            pipeline.append({
                "$match": {"id_estado_tarea": estado_tarea_filtro}  # Aquí puedes usar el ID del estado o el nombre según tu colección
            })

        # Lookup proyecto
        pipeline.extend([
            {
                "$lookup": {
                    "from": "proyecto",
                    "localField": "id_proyecto",
                    "foreignField": "_id",
                    "as": "proyecto"
                }
            },
            {"$unwind": "$proyecto"},

            # Lookup responsable
            {
                "$lookup": {
                    "from": "responsable",
                    "localField": "id_responsable",
                    "foreignField": "_id",
                    "as": "responsable"
                }
            },
            {"$unwind": "$responsable"},

            # Lookup estado_tarea
            {
                "$lookup": {
                    "from": "estado_tarea",
                    "localField": "id_estado_tarea",
                    "foreignField": "_id",
                    "as": "estado_tarea"
                }
            },
            {"$unwind": "$estado_tarea"},

            # Proyección y grupo etario
            {
                "$project": {
                    "_id": 0,
                    "nombre_tarea": 1,
                    "estado_tarea": "$estado_tarea.estado_tarea",
                    "nombre_proyecto": "$proyecto.nombre_proyecto",
                    "nombre_responsable": "$responsable.nombre_responsable",
                    "apellido_responsable": "$responsable.apellido_responsable",
                    "edad": "$responsable.edad",
                    "grupo_etareo": {
                        "$switch": {
                            "branches": [
                                {
                                    "case": {
                                        "$and": [
                                            {"$gt": ["$responsable.edad", 17]},
                                            {"$lte": ["$responsable.edad", 30]}
                                        ]
                                    },
                                    "then": "adulto joven"
                                },
                                {
                                    "case": {
                                        "$and": [
                                            {"$gt": ["$responsable.edad", 30]},
                                            {"$lte": ["$responsable.edad", 50]}
                                        ]
                                    },
                                    "then": "adulto medio"
                                },
                                {
                                    "case": {"$gt": ["$responsable.edad", 50]},
                                    "then": "adulto mayor"
                                }
                            ],
                            "default": "desconocido"
                        }
                    }
                }
            },

            # Orden alfabético
            {"$sort": {"nombre_responsable": 1}}
        ])

        cursor = self.collection.aggregate(pipeline)
        resultados = []
        async for doc in cursor:
            resultados.append(doc)
        return resultados

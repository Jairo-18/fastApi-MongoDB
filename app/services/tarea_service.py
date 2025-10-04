from typing import List
from motor.motor_asyncio import AsyncIOMotorCollection
class TareaService:
    def __init__(self, collection: AsyncIOMotorCollection):
        self.collection = collection

    async def reporte_tareas(self, estado_tarea_filtro: str = None) -> List[dict]: # type: ignore
        pipeline = []
        if estado_tarea_filtro:
            pipeline.append({
                "$match": {"id_estado_tarea": estado_tarea_filtro}
            })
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
            {
                "$lookup": {
                    "from": "responsable",
                    "localField": "id_responsable",
                    "foreignField": "_id",
                    "as": "responsable"
                }
            },
            {"$unwind": "$responsable"},
            {
                "$lookup": {
                    "from": "estado_tarea",
                    "localField": "id_estado_tarea",
                    "foreignField": "_id",
                    "as": "estado_tarea"
                }
            },
            {"$unwind": "$estado_tarea"},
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
            {"$sort": {"nombre_responsable": 1}}
        ])
        cursor = self.collection.aggregate(pipeline)
        resultados = []
        async for doc in cursor:
            resultados.append(doc)
        return resultados

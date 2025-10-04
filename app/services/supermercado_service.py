from typing import List
from motor.motor_asyncio import AsyncIOMotorCollection

class SupermercadoService:
    def __init__(self, collection: AsyncIOMotorCollection):
        self.collection = collection

    async def reporte_supermercado(self) -> List[dict]:
        pipeline = [
            {"$unwind": "$items"},
            {
                "$lookup": {
                    "from": "productos",
                    "localField": "items.producto_id",
                    "foreignField": "_id",
                    "as": "producto"
                }
            },
            {"$unwind": "$producto"},
            {
                "$group": {
                    "_id": "$_id",
                    "cliente_id": {"$first": "$cliente_id"},
                    "fecha": {"$first": "$fecha"},
                    "total": {"$first": "$total"},
                    "productos": {
                        "$push": {
                            "nombre": "$producto.nombre",
                            "precio": "$producto.precio",
                            "cantidad": "$items.cantidad"
                        }
                    }
                }
            },
            {
                "$project": {
                    "_id": 1,
                    "cliente_id": 1,
                    "fecha": 1,
                    "total": 1,
                    "productos": 1
                }
            }
        ]

        cursor = self.collection.aggregate(pipeline)
        resultados: List[dict] = []
        async for doc in cursor:
            resultados.append(doc)
        return resultados

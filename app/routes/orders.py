from fastapi import APIRouter
from app.config.db import orders_collection
from app.schemas.orders import orderEntity, ordersEntity
from bson import ObjectId
from app.models.orders import Orders

orderRouter= APIRouter()

@orderRouter.get('/orders')
async def get_all_orders(): 
  all_orders= orders_collection.find( )
  return ordersEntity(all_orders)

@orderRouter.get('/orders/{id}')
async def get_aingle_order(id:str): 
  get_single_order = orders_collection.find_one({"_id": ObjectId(id)})
  return orderEntity(get_single_order)


@orderRouter.post("/orders")
async def post_new_order(order:Orders):
  orders_collection.insert_one(dict(order))
  find_all_orders = orders_collection.find()
  return ordersEntity(find_all_orders)


@orderRouter.put('/orders/{id}')
async def update_order(id:str, order: Orders): 
  orders_collection.find_one_and_update({"_id": ObjectId(id)}, {"$set": dict(order)})
  find_updated_order = orders_collection.find_one({"_id": ObjectId(id )})
  return orderEntity(find_updated_order)

@orderRouter.delete("/orders/{id}")
async def delete_order(id:str):
  orders_collection.find_one_and_delete({"_id": ObjectId(id)})
  remaining_orders = orders_collection.find()
  return ordersEntity(remaining_orders)

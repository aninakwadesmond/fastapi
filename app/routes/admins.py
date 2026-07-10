from fastapi import APIRouter
from app.config.db import admins_collection
from app.schemas.admins import adminEntity, adminsEntity
from app.models.admins import Admin
from bson import ObjectId

adminRouter = APIRouter()

@adminRouter.get("/admin")
async def get_all_admin():
  all_admins = admins_collection.find()
  return adminsEntity(all_admins)


@adminRouter.get('/admin/{id}')
async def get_single_user(id:str):
  get_single_user = admins_collection.find_one({"_id": ObjectId(id)})
  return adminEntity(get_single_user)


@adminRouter.post("/admin")
async def post_new_user(admin:Admin):
  admins_collection.insert_one(dict(admin))
  
  all_admins = admins_collection.find()

  # print(f'new_user', {new_user})
  return adminsEntity(all_admins)


@adminRouter.put("/admin/{id}")
async def update_admin(admin: Admin, id:str): 
  admins_collection.find_one_and_update({"_id": ObjectId(id)}, {"$set": dict(admin)})
  current_change = admins_collection.find_one({"_id":ObjectId(id)})
  return adminEntity(current_change)

@adminRouter.delete('/admin/{id}')
async def delete_admin(id:str):
  admins_collection.find_one_and_delete({"_id": ObjectId(id)})
  remaining_data = admins_collection.find()
  return adminsEntity(remaining_data)

from fastapi import APIRouter ; 
from config.db import conn
from schemas.user import userEntity, usersEntity
from bson import ObjectId
from models.user import User

userRoute = APIRouter(); 

@userRoute.get('/')
async def get_all_users():
  print('called to get_all')
  all_users = conn.find()
  print('called to get_all after', all_users)
  return  usersEntity(all_users);

@userRoute.get('/{id}')
async def get_one_user(id:str):
  single_user = conn.find_one({"_id": ObjectId(id)})
  return userEntity(single_user)

@userRoute.post("/")
async def add_new_user(user:User):
  conn.insert_one(dict(user))
  get_current_users = conn.find()
  return usersEntity(get_current_users); 


@userRoute.put('/{id}')
async def update_user(id:str , user:User):

  print(user, dict(user))
  conn.find_one_and_update({"_id": ObjectId(id)}, {"$set": dict(user)})
  find_updated_user = conn.find_one({"_id": ObjectId(id)})
  return userEntity(find_updated_user)

@userRoute.delete("/{id}")
async def delete_user(id:str):
  conn.find_one_and_delete({"_id": ObjectId(id)})
  remaining_doucments = conn.find()
  return usersEntity(remaining_doucments)
  
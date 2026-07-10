from fastapi import APIRouter; 
from app.config.db import conn
from schemas.user import userEntity, usersEntity
from bson import ObjectId
from  app.models.user import User

userRoute = APIRouter(); 


@userRoute.get('/user')
async def get_all_users():
  all_users = conn.find()
  return usersEntity(all_users); 

@userRoute.get('/user/{id}')
async def get_user_by_id(id:str): 
  get_one_user = conn.find_one({"_id": ObjectId(id)})
  return userEntity(get_one_user); 

@userRoute.post('/user')
async def add_new_users(user:User): 
  conn.insert_one(dict(user))
  get_all_users = conn.find()
  return usersEntity(get_all_users)

@userRoute.put('/user/{id}')
async def update_user(id:str, user: User): 
  conn.find_one_and_update({"_id": ObjectId(id)}, {"$set": dict(user)})
  find_updated_user = conn.find_one({"_id": ObjectId(id)})
  return userEntity(find_updated_user)

@userRoute.delete('/user/{id}')
async def delete_user(id:str):
  conn.find_one_and_delete({"_id": ObjectId(id)})
  find_remaining_users = conn.find()
  return usersEntity(find_remaining_users)
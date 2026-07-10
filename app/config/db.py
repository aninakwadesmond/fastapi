from pymongo import MongoClient; 

client= MongoClient("mongodb+srv://aninakwahdesmond3_db_user:mista334@cluster0.ypti1pb.mongodb.net/?appName=Cluster0")

conn= client['shop']['users']
orders_collection = client['shop']["orders"]
admins_collection = client['shop']["admins"]

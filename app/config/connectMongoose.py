from pymongo import MongoClient
from pymongo.server_api import ServerApi

uri = "mongodb+srv://aninakwahdesmond3_db_user:mista334@cluster0.ypti1pb.mongodb.net/?appName=Cluster0"

# Create a new client and connect to the server


def connectMongoose(): 
  conn = MongoClient(uri, server_api=ServerApi('1'))

  # Send a ping to confirm a successful connection
  try:
      conn.admin.command('ping')
      print("Pinged your deployment. You successfully connected to MongoDB!")
      return
  except Exception as e:
      print(e)
      return
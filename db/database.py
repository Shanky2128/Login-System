from pymongo import MongoClient
import os

MONGO_URL = "mongodb://localhost:27017"

client = MongoClient(MONGO_URL)
db = client["auth_db"]
users_collection = db["users"]
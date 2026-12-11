import os
from pymongo import MongoClient

client = MongoClient(os.getenv("MONGODB_URI", "mongodb://localhost:27017/"))
db = client["endurance_tracker"]

for item in db.gear.find():
    print(item["brand"], item["model"])
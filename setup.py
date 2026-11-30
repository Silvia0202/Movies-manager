from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.environ["MONGODB_URI"])

original = client["sample_mflix"]["movies"]
movies = client["movie_manager"]["movies"]

if movies.count_documents({}) == 0:
    data = list(original.find().limit(100))
    movies.insert_many(data)
    print("Movies copied successfully!")
else:
    print("Movies already exist.")

client.close()
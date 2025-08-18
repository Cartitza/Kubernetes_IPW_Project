from pymongo import MongoClient
import os

mongo_uri = os.getenv('MONGO_URI', 'mongodb://root:example@mongodb:27017/')

# Connect to MongoDB
client = MongoClient(mongo_uri)
db = client.orders

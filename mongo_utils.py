from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["patient_db"]
collection = db["vitals"]

def save_to_mongo(row):
    collection.insert_one(row.asDict())

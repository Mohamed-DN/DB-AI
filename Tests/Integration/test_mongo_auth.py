import os
from pymongo import MongoClient
import sys

try:
    print("Testing URI connection...")
    uri = f"mongodb://admin:{os.environ['MONGO_PASSWORD']}@127.0.0.1:28017/?authSource=admin"
    client = MongoClient(uri)
    print(client.list_database_names())
    print("URI Success!")
except Exception as e:
    print(f"URI Failed: {e}")

try:
    print("\nTesting Args connection...")
    client = MongoClient(host='127.0.0.1', port=28017, username='admin', password=os.environ['MONGO_PASSWORD'], authSource='admin')
    print(client.list_database_names())
    print("Args Success!")
except Exception as e:
    print(f"Args Failed: {e}")

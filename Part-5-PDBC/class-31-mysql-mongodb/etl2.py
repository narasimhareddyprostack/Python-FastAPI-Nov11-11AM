import requests
from pymongo import MongoClient


API_URL = "https://jsonplaceholder.typicode.com/users"
MONGODB_URI = "mongodb://localhost:27017/"
DATABASE_NAME = "userdb"
COLLECTION_NAME = "users"


def fetch_users():
	response = requests.get(API_URL, timeout=30)
	response.raise_for_status()
	users = response.json()
	return [
		{"uid": user["id"], "uname": user["name"], "city": user["address"]["city"]}
		for user in users
	]


def save_users(users):
	with MongoClient(MONGODB_URI) as client:
		collection = client[DATABASE_NAME][COLLECTION_NAME]
		if users:
			collection.insert_many(users)
		print(f"Inserted {len(users)} users into {DATABASE_NAME}.{COLLECTION_NAME}")


if __name__ == "__main__":
	save_users(fetch_users())

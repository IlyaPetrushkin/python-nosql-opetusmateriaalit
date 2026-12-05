import os

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv()
client = MongoClient(os.environ["MONGODB_URI"])
database_name = os.getenv("MONGODB_DATABASE", "nosql_course")
books = client[database_name]["books"]

client.admin.command("ping")
print(f"Yhteys toimii. Kokoelma: {database_name}.books")

for book in books.find({}, {"_id": 0, "title": 1}).limit(5):
    print(book)

result = books.insert_one({
    "book_id": "book-demo-001",
    "title": "Kurssin testikirja",
    "author": "A. Esimerkki",
    "year": 2025,
    "genres": ["tieteiskirjallisuus", "seikkailu"],
    "available": True,
})

print(f"Kirja lisättiin. MongoDB:n _id: {result.inserted_id}")

client.close()
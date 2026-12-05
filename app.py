import json
import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient


ROOT = Path(__file__).parent
SAMPLE_DATA = ROOT / "data" / "books.json"


def main() -> None:
    load_dotenv(ROOT / ".env")

    uri = os.getenv("MONGODB_URI")
    if not uri:
        raise SystemExit(
            "MONGODB_URI-muuttujaa ei ole määritetty. Kopioi .env.example "
            ".env-tiedostoksi ja lisää siihen Atlas-yhteysmerkkijonosi."
        )

    database_name = os.getenv("MONGODB_DATABASE", "nosql_course")
    with MongoClient(uri, serverSelectionTimeoutMS=5000) as client:
        client.admin.command("ping")
        print("Yhteys MongoDB Atlasiin muodostettu.")

        books = client[database_name]["books"]
        with SAMPLE_DATA.open(encoding="utf-8") as sample_file:
            sample_books = json.load(sample_file)

        for book in sample_books:
            books.update_one(
                {"book_id": book["book_id"]},
                {"$setOnInsert": book},
                upsert=True,
            )

        print(f"Esimerkkidata on valmis tietokannassa {database_name}.books.")
        print("Tieteiskirjallisuuden kirjat:")
        for book in books.find(
            {"genres": "tieteiskirjallisuus"},
            {"_id": 0, "title": 1, "author": 1, "year": 1},
        ).sort("year", -1):
            print(book)

        print("Kirjojen määrä lajityypeittäin:")
        pipeline = [
            {"$unwind": "$genres"},
            {"$group": {"_id": "$genres", "book_count": {"$sum": 1}}},
            {"$sort": {"book_count": -1, "_id": 1}},
        ]
        for result in books.aggregate(pipeline):
            print(result)


if __name__ == "__main__":
    main()

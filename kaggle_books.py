import json
import os
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from pymongo import MongoClient, ReplaceOne


ROOT = Path(__file__).parent
KAGGLE_DATA = ROOT / "data" / "kaggle_books.json"
DEFAULT_DATABASE_NAME = "kaggle_books"
COLLECTION_NAME = "books"


def load_kaggle_books() -> list[dict[str, Any]]:
    with KAGGLE_DATA.open(encoding="utf-8") as data_file:
        books = json.load(data_file)

    if not isinstance(books, list) or not all(
        isinstance(book, dict) for book in books
    ):
        raise ValueError("Kaggle-aineiston pitää olla lista JSON-dokumentteja.")

    book_ids = [book.get("bookID") for book in books]
    if any(type(book_id) is not int for book_id in book_ids):
        raise ValueError("Jokaisella Kaggle-kirjalla pitää olla kokonaislukumuotoinen bookID.")
    if len(book_ids) != len(set(book_ids)):
        raise ValueError("Kaggle-aineisto sisältää duplikaatteja bookID-arvoja.")

    return books


def main() -> None:
    load_dotenv(ROOT / ".env")

    uri = os.getenv("MONGODB_URI")
    if not uri:
        raise SystemExit(
            "MONGODB_URI-muuttujaa ei ole määritetty. Kopioi .env.example "
            ".env-tiedostoksi ja lisää siihen Atlas-yhteysmerkkijonosi."
        )

    database_name = os.getenv("MONGODB_DATABASE_ANALYSIS", DEFAULT_DATABASE_NAME)
    kaggle_books = load_kaggle_books()
    operations = [
        ReplaceOne({"bookID": book["bookID"]}, book, upsert=True)
        for book in kaggle_books
    ]

    with MongoClient(uri, serverSelectionTimeoutMS=5000) as client:
        client.admin.command("ping")
        collection = client[database_name][COLLECTION_NAME]
        result = collection.bulk_write(operations, ordered=False)

    print("Yhteys MongoDB Atlasiin muodostettu.")
    print(f"Kokoelma: {database_name}.{COLLECTION_NAME}")
    print(f"Kirjoja aineistossa: {len(kaggle_books)}")
    print(
        f"Lisätty: {result.upserted_count}, "
        f"päivitetty: {result.modified_count}."
    )


if __name__ == "__main__":
    main()

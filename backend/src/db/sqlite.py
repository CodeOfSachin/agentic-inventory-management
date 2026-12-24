import sqlite3

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "inventory.db"    # backend/inventory.db


def get_connection() -> sqlite3.Connection:
    # Opens the database and creates it if it doesn't exist
    connection = sqlite3.connect(DATABASE_PATH)
    return connection


def initialize_database() -> None:
    connection = get_connection()
    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS products(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL CHECK(length(name) >= 2),
                sku TEXT NOT NULL UNIQUE CHECK(length(sku) >= 3),
                quantity INTEGER NOT NULL CHECK(quantity >= 0),
                price_minor INTEGER NOT NULL CHECK(price_minor BETWEEN 1 AND 9999999),
                description TEXT
            ) STRICT;
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS users(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL CHECK(length(name) >= 2),
                email TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role TEXT NOT NULL
            ) STRICT;
        """)

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()

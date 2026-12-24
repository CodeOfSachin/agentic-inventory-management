
import sqlite3
from pathlib import Path
from loguru import logger


class Database:
    BASE_DIR = Path(__file__).resolve().parents[2]
    DATABASE_PATH = BASE_DIR / "shop_database.db"

    @staticmethod
    def get_connection() -> sqlite3.Connection:
        try:
            connection = sqlite3.connect(Database.DATABASE_PATH)
            logger.info("Database connection established")
            return connection

        except sqlite3.Error:
            logger.exception("Failed to connect to database")
            raise

    @staticmethod
    def initialize_database() -> None:
        connection = Database.get_connection()

        try:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS products(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name VARCHAR(100) NOT NULL CHECK(length(name) >= 2),
                    sku VARCHAR(50) NOT NULL UNIQUE CHECK(length(sku) >= 3),
                    quantity INTEGER NOT NULL CHECK(quantity >= 0),
                    price_minor INTEGER NOT NULL CHECK(price_minor BETWEEN 1 AND 9999999),
                    description VARCHAR(500)
                ) STRICT;
            """)

            connection.execute("""
                CREATE TABLE IF NOT EXISTS users(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name VARCHAR(100) NOT NULL CHECK(length(name) >= 2),
                    email VARCHAR(255) NOT NULL UNIQUE,
                    password VARCHAR(255) NOT NULL,
                    role VARCHAR(50) NOT NULL
                ) STRICT;
            """)

            connection.commit()
            logger.success("Database tables initialized successfully")

        except sqlite3.Error:
            connection.rollback()
            logger.exception("Database initialization failed")
            raise

        finally:
            connection.close()
            logger.debug("Database connection closed")


if __name__ == "__main__":
    Database.initialize_database()
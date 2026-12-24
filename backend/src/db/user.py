import sqlite3

from loguru import logger
from pwdlib import PasswordHash

from src.models.user import UserCreate

from src.db.sqlite import Database

password_hash = PasswordHash.recommended()

def insert_user(user: UserCreate) -> int:
    connection = Database.get_connection()

    try:
        hashed_password = password_hash.hash(user.password)

        cursor = connection.execute(
            """
            INSERT INTO users (
                name,
                email,
                password,
                role
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                user.name,
                user.email,
                hashed_password,
                user.role
            ),
        )

        user_id = cursor.lastrowid

        if user_id is None:
            raise sqlite3.DatabaseError(
                "Insert returned no user ID"
            )

        connection.commit()

        logger.success("User created successfully with ID: {}", user_id)

        return user_id

    except sqlite3.IntegrityError:
        connection.rollback()
        logger.warning("User insertion failed: duplicate or invalid data")
        raise

    except sqlite3.Error:
        connection.rollback()
        logger.exception("Failed to insert user")
        raise

    finally:
        connection.close()
        logger.debug("User database connection closed")


if __name__ == "__main__":
    user = UserCreate(
        name="John",
        email="john@gmail.com",
        password="john12345",
        role="customer"
    )

    user_id = insert_user(user)

    print(f"User created with ID: {user_id}")
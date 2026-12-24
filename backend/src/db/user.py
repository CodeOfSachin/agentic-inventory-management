import sqlite3

from pwdlib import PasswordHash

from src.db.sqlite import get_connection
from src.models.user import UserCreate

password_hash = PasswordHash.recommended()


def insert_user(user: UserCreate) -> int:
    connection = get_connection()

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

        return user_id

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":

    user = UserCreate(
        name="John",
        email="john@gmail.com",
        password="john12345",
        role="customer"
    )

    user_id = insert_user(user)

    print(f"User created with ID: {user_id}")
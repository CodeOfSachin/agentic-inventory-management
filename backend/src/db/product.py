import sqlite3

from loguru import logger

from src.db.sqlite import Database
from src.models.product import ProductCreate


def insert_product(product: ProductCreate) -> int:
    connection = Database.get_connection()

    try:
        price_minor = int(product.price * 100)

        cursor = connection.execute(
            """
            INSERT INTO products (
                name,
                sku,
                quantity,
                price_minor,
                description
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                product.name,
                product.sku,
                product.quantity,
                price_minor,
                product.description
            ),
        )

        product_id = cursor.lastrowid

        if product_id is None:
            raise sqlite3.DatabaseError(
                "Insert returned no product ID"
            )

        connection.commit()

        logger.success(
            "Product '{}' created successfully with ID: {}",
            product.name,
            product_id
        )

        return product_id

    except sqlite3.IntegrityError:
        connection.rollback()
        logger.warning("Product insertion failed: duplicate or invalid data")
        raise

    except sqlite3.Error:
        connection.rollback()
        logger.exception("Failed to insert product")
        raise

    finally:
        connection.close()
        logger.debug("Product database connection closed")


if __name__ == "__main__":
    product = ProductCreate(
        name="Mouse",
        sku="MOU-001",
        quantity=3,
        price="19.99",
        description="Wireless mouse"
    )

    product_id = insert_product(product)

    print(f"Product created with ID: {product_id}")
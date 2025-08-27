import psycopg2
from datetime import datetime
now = datetime.now()

class Database:
    def __init__(self):
        self.conn = psycopg2.connect(
            dbname="my_database",
            user="umar",
            password="123",
            host="localhost",
            port="5432"
        )
        self.cursor = self.conn.cursor()
        self.create_tables()


    def create_tables(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id SERIAL PRIMARY KEY,
                name TEXT NOT NULL,
                created_at TIMESTAMP NOT NULL DEFAULT NOW(),
                updated_at TIMESTAMP DEFAULT NOW()
            );
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id SERIAL PRIMARY KEY,
                category_id INTEGER REFERENCES categories(id) ON DELETE CASCADE,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                created_at TIMESTAMP NOT NULL DEFAULT NOW(),
                updated_at TIMESTAMP DEFAULT NOW()
            );
        """)

        self.conn.commit()
db=Database()

class Categories:
    def __init__(self, db):
        self.conn = db.conn
        self.cursor = db.cursor

    def create(self):
        name = input("Enter category name: ")
        created_at = datetime.now()
        updated_at = datetime.now()

        self.cursor.execute(
            """
            INSERT INTO categories (name, created_at, updated_at)
            VALUES (%s, %s, %s)
            """,
            (name, created_at, updated_at)
        )
        self.conn.commit()
        print(" Category created!")

    def read(self):
        self.cursor.execute("SELECT * FROM categories ORDER BY id")
        rows = self.cursor.fetchall()
        print(" Categories:")
        for row in rows:
            print(row)

    def update(self):
        self.read()
        id = input("Enter category ID to update: ")
        self.cursor.execute("SELECT id FROM categories WHERE id=%s", (id,))
        if self.cursor.fetchone() is None:
            print("Category ID not found")
            return

        new_name = input("Enter new name: ")
        self.cursor.execute(
            "UPDATE categories SET name=%s, updated_at=NOW() WHERE id=%s",
            (new_name, id)
        )
        self.conn.commit()
        print("Category updated!")

    def delete(self):
        self.read()
        id = input("Enter category ID to delete: ")
        self.cursor.execute("SELECT id FROM categories WHERE id=%s", (id,))
        if self.cursor.fetchone() is None:
            print("Category ID not found!")
            return
        self.cursor.execute("DELETE FROM categories WHERE id=%s", (id,))
        self.conn.commit()
        print("Category deleted!")



class ProductsCRUD:
    def __init__(self, db):
        self.conn = db.conn
        self.cursor = db.cursor

    def create(self):
        Categories(self).read()
        category_id = int(input("Enter category ID: "))

        self.cursor.execute("SELECT id FROM categories WHERE id=%s", (category_id,))
        if self.cursor.fetchone() is None:
            print(" Category ID not found!")
            return
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        created_at = datetime.now()
        updated_at = datetime.now()


        self.cursor.execute(
            "INSERT INTO products (category_id, name, price, created_at, updated_at) VALUES (%s, %s, %s, %s, %s)",
            (category_id, name, price, created_at, updated_at)
        )
        self.conn.commit()
        print(" Product created!")

    def read(self):
        self.cursor.execute("""
            SELECT p.id, p.name, c.name as category, p.price
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id
            ORDER BY p.id
        """)
        rows = self.cursor.fetchall()
        print("Products:")
        for row in rows:
            print(row)

    def update(self):
        self.read()
        prod_id = input("Enter product ID to update: ")
        self.cursor.execute("SELECT id FROM products WHERE id=%s", (prod_id,))
        if self.cursor.fetchone() is None:
            print(" Product ID not found!")
            return

        name = input("Enter new product name: ")
        price = float(input("Enter new product price: "))
        self.cursor.execute(
            "UPDATE products SET name=%s, price=%s, updated_at=NOW() WHERE id=%s",
            (name, price, prod_id)
        )
        self.conn.commit()
        print("Product updated!")

    def delete(self):
        self.read()
        prod_id = input("Enter product ID to delete: ")
        self.cursor.execute("SELECT id FROM products WHERE id=%s", (prod_id,))
        if self.cursor.fetchone() is None:
            print("❌ Product ID not found!")
            return
        self.cursor.execute("DELETE FROM products WHERE id=%s", (prod_id,))
        self.conn.commit()
        print("Product deleted!")

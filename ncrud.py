import sqlite3
import datetime
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


class Database:
    def __init__(self):
        self.conn = sqlite3.connect('database.db')
        self.cursor = self.conn.cursor()
        self.cursor.execute("PRAGMA foreign_keys = ON;")
        self.conn.commit()

db=Database()
def create_tables(self):
        self.cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 name TEXT NOT NULL,
                 created_at TEXT NOT NULL,
                 updated_at TEXT NOT NULL
    );
""")

        self.cursor.execute("""
                            CREATE TABLE IF NOT EXISTS products
                            (
                                id  INTEGER PRIMARY KEY AUTOINCREMENT,
                                name TEXT NOT NULL,
                                price REAL NOT NULL,
                                created_at TEXT NOT NULL,
                                updated_at TEXT NOT NULL,
                                FOREIGN KEY(category_id) REFERENCES categories(id) ON DELETE CASCADE
                                );
                            """)

        self.conn.commit()

class Categories:
    def __init__(self,db):
        self.conn = db.conn
        self.cursor = db.cursor

    def create(self):
        name = input("Enter category name: ")
        created_at = now
        updated_at = 'nill'

        self.cursor.execute(
            "INSERT INTO categories (name, created_at, updated_at) VALUES (?, ?, ?)",
            ( name, created_at, updated_at,)
        )
        self.conn.commit()
        print("Category created!")

    def read(self):
        self.cursor.execute("SELECT * FROM categories")
        rows = self.cursor.fetchall()
        print("Categories:")
        for row in rows:
            print(row)

    def update(self):
        self.read()
        id = input("Enter category ID to update: ")
        self.cursor.execute("SELECT created_at FROM categories WHERE id=?", (id,))
        row = self.cursor.fetchone()
        if row is None:
            print("Category ID not found!")
            return

        created_at = 'nill'
        new_name = input("Enter new name: ")
        updated_at = now

        self.cursor.execute(
            "UPDATE categories SET name=?, created_at=?, updated_at=? WHERE id=?",
            (new_name, created_at, updated_at, id)
        )
        self.conn.commit()
        print("Category updated!")
    def delete(self):
        self.read()
        id = input("Enter category ID to delete: ")
        self.cursor.execute("SELECT id FROM categories WHERE id=?", (id,))
        if self.cursor.fetchone() is None:
            print(" Category ID not found!")
            return
        self.cursor.execute("DELETE FROM categories WHERE id=?", (id,))
        self.conn.commit()
        print(" Category deleted!")

class ProductsCRUD:
    def __init__(self, db):
        self.conn = db.conn
        self.cursor = db.cursor

    def create(self):

        Categories(self).read()

        category_id = int(input("category_id: "))
        name = input("product name: ")
        price = int(input("Enter product price: "))
        created_at = now
        updated_at = 'nill'

        self.cursor.execute("SELECT id FROM categories WHERE id = ?", (category_id,))
        if self.cursor.fetchone() is None:
            print("Category ID not found!")
            return

        self.cursor.execute(
            "INSERT INTO products (category_id, name, price, created_at, updated_at) VALUES (?, ?, ?, ?, ?)",
            (category_id, name, price, created_at, updated_at)
        )
        self.conn.commit()
        print("Product created!")

    def read(self):
        self.cursor.execute("""
                            SELECT p.id, p.name, c1.name as category, p.price
                            FROM products p
                            LEFT JOIN categories c1 ON p.category_id = c1.id
                            """)
        rows = self.cursor.fetchall()
        print("Products:")
        for row in rows:
            print(row)

    def update(self):
        self.read()
        prod_id = input("Enter product ID to update: ")
        created_at = 'nill'
        updated_at = now

        self.cursor.execute("SELECT id FROM products WHERE id=?", (prod_id,))
        if self.cursor.fetchone() is None:
            print(" Product ID not found!")
            return
        name = input("Enter new product name: ")
        try:
            price = float(input("Enter new price: "))
        except ValueError:
            print(" Invalid price!")
            return
        "UPDATE products SET name=?, price=?, created_at=?, updated_at=? WHERE id=?",
        (name, price, created_at, updated_at, prod_id)
        self.conn.commit()
        print("Product updated!")

    def delete(self):
        self.read()
        prod_id = input("Enter product ID to delete: ")
        self.cursor.execute("SELECT id FROM products WHERE id=?", (prod_id,))
        if self.cursor.fetchone() is None:
            print("Product ID not found!")
            return
        self.cursor.execute("DELETE FROM products WHERE id=?", (prod_id,))
        self.conn.commit()
        print("Product deleted!")

    def checkrec(self):
        self.cursor.execute("""
                            SELECT p.id, p.name, c.name as category, p.price
                            FROM products p LEFT JOIN categories c ON p.category_id = c.id""")
        rows = self.cursor.fetchall()
        for row in rows:
            print(row)

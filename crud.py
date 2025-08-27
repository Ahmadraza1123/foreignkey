import sqlite3

class Electronics:
    def __init__(self):
        self.connection = sqlite3.connect("database.sqlite")
        self.cursor = self.connection.cursor()

        self.cursor.execute("""
                            CREATE TABLE IF NOT EXISTS iteam
                            (
                                "iteam_id" INTEGER PRIMARY KEY AUTOINCREMENT,
                                "iteam_name" TEXT
                                NOT
                                NULL,
                                "iteam_price"
                                INTEGER
                                NOT
                                NULL
                            )
                            """)

        self.cursor.execute("""
                            CREATE TABLE IF NOT EXISTS iteam_detail
                            (
                                iteam_id
                                INTEGER
                                PRIMARY
                                KEY
                                AUTOINCREMENT,
                                iteam_colour
                                TEXT,
                                iteam_warinty
                                TEXT,
                                iteam_brand
                                TEXT,
                                FOREIGN
                                KEY
                            (
                                iteam_id
                            ) REFERENCES iteam
                            (
                                iteam_id
                            )
                                )
                            """)

        self.connection.commit()

    def create_product(self):
        iteam_id = int(input("Enter Product_id: "))
        iteam_name = input("Enter product name: ")
        iteam_price = int(input("Enter product price: "))
        self.cursor.execute(
            "INSERT INTO iteam(iteam_id,iteam_name,iteam_price) VALUES (? ,?, ?)",
            (iteam_id,iteam_name,iteam_price)
        )
        self.connection.commit()
        print(f" Product '{iteam_name}' added successfully")

    def create_detail(self):
        iteam_id = int(input("Enter product ID: "))

        self.cursor.execute("SELECT * FROM iteam detail WHERE  iteam_id = ?", ( iteam_id,))
        if not self.cursor.fetchone():
            print("Product ID not found. Please create product first.")
            return

        iteam_color = input("Enter color: ")
        iteam_warinty = input("Enter warranty: ")
        self.cursor.execute(
            "INSERT INTO iteam_detail (iteam_id,iteam_colour,iteam_warinty) VALUES (?, ?, ?)",
            ( iteam_id,iteam_color, iteam_warinty)
        )
        self.connection.commit()
        print("Product details added successfully!")

    def read_all_products(self):
        self.cursor.execute("""
                            SELECT iteam.iteam_id,
                                   iteam.iteam_name,
                                   iteam.iteam_price,
                                   iteam_detail.iteam_colour,
                                   iteam_detail.iteam_warinty
                            FROM iteam  LEFT JOIN iteam_detail
                                   ON iteam.iteam_id = iteam_detail.iteam_id 
                            """)
        rows = self.cursor.fetchall()

        if not rows:
            print("No products available.")
        else:
            print("List of Products:")
            for row in rows:
                print(f"ID: {row[0]}, Name: {row[1]}, Price: Rs.{row[2]}, Color: {row[3]}, Warranty: {row[4]}")



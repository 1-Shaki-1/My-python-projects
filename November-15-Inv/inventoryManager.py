import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inventoryDB.db")


class InventoryManager:
    def __init__(self):
        self.create_table()

    def create_table(self):
        conn = sqlite3.connect(DB_PATH)       # 1. connect to db
        cursor = conn.cursor()                 # 2. bridge to execute SQL commands
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT,
                quantity INTEGER,
                price REAL
            )
        """)                                   # 3. execute
        conn.commit()                          # 4. commit
        conn.close()                           # 5. close

    def add_item(self, name, category, quantity, price):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO items (name, category, quantity, price) VALUES (?, ?, ?, ?)",
            (name, category, quantity, price)
        )
        conn.commit()
        conn.close()
        
    def update_item(self, item_id, name, category, quantity, price):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE items SET name = ?, category = ?, quantity = ?, price = ? WHERE id = ?",
            (name, category, quantity, price, item_id)
        )
        conn.commit()
        conn.close()
        
        
    def get_all_items(self):
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, category, quantity, price FROM items")
            items = cursor.fetchall()
            conn.close()
            return items
        
    def get_category_items(self, category):
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM items WHERE category = ?", (category,))
            items = cursor.fetchall()
            conn.close()
            return items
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
                price REAL DEFAULT 0.00,
                low_stock_threshold INTEGER DEFAULT 5
            )
        """)           
        # 3. execute
        conn.commit()                          # 4. commit
        conn.close()                           # 5. close

    def add_item(self, name, category, quantity, price, low_stock_threshold):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM items ORDER BY id")
        existing_ids = [row[0] for row in cursor.fetchall()]

        next_id = 1
        for existing_id in existing_ids:
            if existing_id == next_id:
                next_id += 1
            elif existing_id > next_id:
                break

        cursor.execute(
            "INSERT INTO items (id, name, category, quantity, price, low_stock_threshold) VALUES (?, ?, ?, ?, ?, ?)",
            (next_id, name.capitalize(), category, quantity, price, low_stock_threshold)
        )
        conn.commit()
        conn.close()
        
    def update_item(self, item_id, name, category, quantity, price, low_stock_threshold):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE items SET name = ?, category = ?, quantity = ?, price = ?, low_stock_threshold = ? WHERE id = ?",
            (name.capitalize(), category, quantity, price, low_stock_threshold, item_id)
        )
        conn.commit()
        conn.close()
        
    def delete_item(self, item_id):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM items WHERE id = ?", (item_id,))
        
        cursor.execute("SELECT COUNT(*) FROM items")
        row = cursor.fetchone()
        if row[0] == 0:
            cursor.execute("DELETE FROM sqlite_sequence WHERE name = 'items'") # Deletes the auto-increment sequence for  items table if empty
        elif row is None:
            return  # No rows found, exit the function
        
        existing_ids = [row[0] for row in cursor.fetchall()]
        for i in range(0, existing_ids[-1]):  # Loop through the range of existing IDs
            cursor.execute("SELECT id FROM items ORDER BY id")
            old_ids = [row[0] for row in cursor.fetchall()]
            for old_id in old_ids:
                if old_id > i + 1:
                    cursor.execute("UPDATE items SET id = ? WHERE id = ?", (old_id - 1, old_id))
        conn.commit()
        conn.close()
        
        
    def get_all_items(self):
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("SELECT id, name, category, quantity, price, low_stock_threshold FROM items ORDER BY id ASC")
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
        
        
    def search_item(self,query, criteria ):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        if criteria == "ID":
            cursor.execute(
                "SELECT id, name, category, quantity, price, low_stock_threshold FROM items WHERE id = ?",
                (query,)
            )  
        elif criteria == "Name":
            cursor.execute(
                "SELECT id, name, category, quantity, price, low_stock_threshold FROM items WHERE name LIKE ?",
                (f"%{query}%",)
            )
        elif criteria == "Category":
            cursor.execute(
                "SELECT id, name, category, quantity, price, low_stock_threshold FROM items WHERE category LIKE ?",
                (f"%{query}%",)
            )        
        items = cursor.fetchall()
        conn.close()
        return items
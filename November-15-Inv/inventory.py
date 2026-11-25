import tkinter as tk
from tkinter import ttk
import inventoryManager  # Assuming inventoryManager.py is in the same directory

class InventoryFrontend:
    def __init__(self, root):
        self.root = root
        self.root.title("Inventory Management System")
        self.root.geometry("950x620") # size
        self.root.configure(bg="#f4f6f9")

        # Configure clean ttk styling
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", rowheight=28, font=("Arial", 10)) # Taller rows, Clean table view by using treeview
        self.style.configure("Treeview.Heading", font=("Arial", 10, "bold")) # Bold headers for better readability

        # Build the layout sections
        self._build_top_bar()
        self._build_main_area()
        self._build_bottom_bar()
        self._load_dummy_data()

    # ==========================================
    # 1. TOP BAR: Search & Low-Stock Alert Banner
    # ==========================================
    def _build_top_bar(self):
        top_frame = tk.Frame(self.root, bg="#f4f6f9")
        top_frame.pack(fill=tk.X, padx=20, pady=(15, 5))

        # Search Controls (Left side)
        search_frame = tk.Frame(top_frame, bg="#f4f6f9")
        search_frame.pack(side=tk.LEFT)

        tk.Label(search_frame, text="Search:", bg="#ffffff", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=(0, 5))
        
        # Using ttk.Entry for search input 
        self.search_entry = ttk.Entry(search_frame, width=25)
        self.search_entry.pack(side=tk.LEFT, padx=5)

        # Using ttk.Combobox for search criteria selection
        self.search_by_combo = ttk.Combobox(
            search_frame, 
            values=["ID", "Name", "Category"], 
            state="readonly", 
            width=10
        )
        self.search_by_combo.current(1)  # Default to "Name"
        self.search_by_combo.pack(side=tk.LEFT, padx=5)

        # Search and Reset Buttons
        ttk.Button(search_frame, text="Search").pack(side=tk.LEFT, padx=2)
        ttk.Button(search_frame, text="Reset").pack(side=tk.LEFT, padx=2)

        # Low-Stock Alert Banner (Right side)
        self.alert_label = tk.Label(
            top_frame,
            text="Low Stock Alert: 1 item below threshold!",
            bg="#fee2e2",
            fg="#b91c1c",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=6,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.alert_label.pack(side=tk.RIGHT)

    # ==========================================
    # 2. MAIN AREA: Table (Left) + Form (Right)
    # ==========================================
    def _build_main_area(self):
        # Main container frame for the table and form
        main_frame = tk.Frame(self.root, bg="#f4f6f9")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # --- LEFT SIDE: Inventory Table ---
        table_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID)
        table_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

        # Define the columns for the Treeview table
        columns = inventoryManager.InventoryManager().get_all_items()
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")

        # Column Headers
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Item Name")
        self.tree.heading("category", text="Category")
        self.tree.heading("quantity", text="Quantity")
        self.tree.heading("status", text="Status")

        # Column Widths
        self.tree.column("id", width=60, anchor=tk.CENTER)
        self.tree.column("name", width=180, anchor=tk.W)
        self.tree.column("category", width=120, anchor=tk.W)
        self.tree.column("quantity", width=110, anchor=tk.CENTER)
        self.tree.column("status", width=100, anchor=tk.CENTER)

        # Tag styling for low-stock rows
        self.tree.tag_configure("low_stock", background="#fee2e2", foreground="#991b1b")

        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        # Pack the scrollbar and treeview
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(fill=tk.BOTH, expand=True)

        # --- RIGHT SIDE: Add / Update Item Form ---
        form_frame = tk.Frame(main_frame, bg="white", bd=1, relief=tk.SOLID, padx=15, pady=15)
        form_frame.pack(side=tk.RIGHT, fill=tk.Y)

        # Form Title
        tk.Label(form_frame, text="Item Details", bg="white", font=("Arial", 12, "bold")).pack(anchor=tk.W, pady=(0, 15))

        # Input Fields
        self._create_form_field(form_frame, "Item ID:")
        self.id_entry = ttk.Entry(form_frame, width=25)
        self.id_entry.pack(fill=tk.X, pady=(0, 10))

        self._create_form_field(form_frame, "Item Name:")
        self.name_entry = ttk.Entry(form_frame, width=25)
        self.name_entry.pack(fill=tk.X, pady=(0, 10))

        # Category dropdown using ttk.Combobox 
        self._create_form_field(form_frame, "Category:")
        self.category_combo = ttk.Combobox(
            form_frame, 
            values=["Electronics", "Sensors", "Hardware", "Tools", "Office"], 
            width=23
        )
        self.category_combo.pack(fill=tk.X, pady=(0, 10))

        # Quantity input field
        self._create_form_field(form_frame, "Quantity:")
        self.qty_entry = ttk.Entry(form_frame, width=25)
        self.qty_entry.pack(fill=tk.X, pady=(0, 10))

        self._create_form_field(form_frame, "Low-Stock Threshold:")
        self.threshold_entry = ttk.Entry(form_frame, width=25)
        self.threshold_entry.insert(0, "5")  # Default threshold placeholder
        self.threshold_entry.pack(fill=tk.X, pady=(0, 20))

        # CRUD Action Buttons
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.pack(fill=tk.X)

        tk.Button(btn_frame, text="Add Item", bg="#16a34a", fg="white", font=("Arial", 10, "bold"), pady=5).pack(fill=tk.X, pady=3)
        tk.Button(btn_frame, text="Update Selected", bg="#2563eb", fg="white", font=("Arial", 10, "bold"), pady=5).pack(fill=tk.X, pady=3)
        tk.Button(btn_frame, text="Delete Selected", bg="#dc2626", fg="white", font=("Arial", 10, "bold"), pady=5).pack(fill=tk.X, pady=3)
        ttk.Button(btn_frame, text="Clear Form").pack(fill=tk.X, pady=(8, 0))

    # ==========================================
    # 3. BOTTOM BAR: Quick Increment / Decrement
    # ==========================================
    def _build_bottom_bar(self):
        bottom_frame = tk.Frame(self.root, bg="#e2e8f0", bd=1, relief=tk.SOLID, padx=15, pady=10)
        bottom_frame.pack(fill=tk.X, padx=20, pady=(0, 15))

        # Quick Stock Adjust Section
        tk.Label(
            bottom_frame, 
            text="Quick Stock Adjust (Select an item above):", 
            bg="#e2e8f0", 
            font=("Arial", 10, "bold")
        ).pack(side=tk.LEFT)

        tk.Button(
            bottom_frame, 
            text="➖ Decrement (-1)", 
            bg="#f59e0b", 
            fg="white", 
            font=("Arial", 10, "bold"), 
            padx=10
        ).pack(side=tk.LEFT, padx=10)

        tk.Button(
            bottom_frame, 
            text="➕ Increment (+1)", 
            bg="#0d9488", 
            fg="white", 
            font=("Arial", 10, "bold"), 
            padx=10
        ).pack(side=tk.LEFT)

    # Helper to keep form labels neat
    def _create_form_field(self, parent, label_text):
        tk.Label(parent, text=label_text, bg="white", font=("Arial", 9, "bold")).pack(anchor=tk.W, pady=(0, 2))

    # Visual placeholder data so you can see how the table looks
    def _load_dummy_data(self):
        sample_items = [
            ("101", "ESP32 Microcontroller", "Electronics", "10 pc available", "OK"),
            ("102", "BNO085 IMU Sensor", "Sensors", "3 pc available", "LOW STOCK"),
            ("103", "M3 Brass Standoffs", "Hardware", "25 pc available", "OK"),
        ]
        for item in sample_items:
            tag = ("low_stock",) if item[4] == "LOW STOCK" else ()
            self.tree.insert("", tk.END, values=item, tags=tag)


if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryFrontend(root)
    root.mainloop()
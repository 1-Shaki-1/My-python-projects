import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import inventoryManager  # Assuming inventoryManager.py is in the same directory

class InventoryFrontend:
    def __init__(self, root):
        
        self.main_color = "#12366d"  # Deep blue for main background
        self.accent_color = "#2563eb"  # Bright blue for buttons and highlights
        self.warning_color = "#dc2626"  # Red for warnings and errors
        
        self.root = root
        self.root.title("Inventory Management System")
        self.root.geometry("950x720") # size
        self.root.configure(bg=self.main_color) # light gray background
        
       

        # Configure clean ttk styling
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", rowheight=28, font=("Arial", 10)) # Taller rows, Clean table view by using treeview
        self.style.configure("Treeview.Heading", font=("Arial", 10, "bold")) # Bold headers for better readability

        # Build the layout sections
        self._build_top_bar()
        self._build_main_area()
        self._build_bottom_bar()
        self.load_items()
        self.load_warning_alert()  # Load low-stock alert on startup
        
        
        
        

    # ==========================================
    # 1. TOP BAR: Search & Low-Stock Alert Banner
    # ==========================================
    def _build_top_bar(self):
        top_frame = tk.Frame(self.root, bg=self.main_color)
        top_frame.pack(fill=tk.X, padx=20, pady=(15, 5))

        # Search Controls (Left side)
        search_frame = tk.Frame(top_frame, bg=self.main_color)
        search_frame.pack(side=tk.LEFT)

        tk.Label(search_frame, text="Search:", bg=self.main_color, font=("Arial", 10, "bold"),fg="white").pack(side=tk.LEFT, padx=(0, 5))
        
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
        ttk.Button(search_frame, text="Search", command=self.search).pack(side=tk.LEFT, padx=2)
        ttk.Button(search_frame, text="Reset", command=self.reset_search).pack(side=tk.LEFT, padx=2)

        # Low-Stock Alert Banner (Right side)
        self.alert_label = tk.Label(
            top_frame,
            text="Low Stock Alert: 1 item below threshold!",
            bg=self.warning_color,
            fg="white",
            font=("Arial", 10, "bold"),
            padx=12,
            pady=6,
            relief=tk.SOLID,
            borderwidth=1,
            
        )
        self.alert_label.pack(side=tk.RIGHT)

    # ==========================================
    # 2. MAIN AREA: Table (Left) + Form (Right)
    # ==========================================
    def _build_main_area(self):
        # Main container frame for the table and form
        main_frame = tk.Frame(self.root, bg=self.main_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # --- LEFT SIDE: Inventory Table ---
        table_frame = tk.Frame(main_frame, bg=self.main_color, bd=1, relief=tk.SOLID)
        table_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

        # Define the columns for the Treeview table
        columns = ("#", "name", "category", "quantity", "price", "status")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings")
        self.tree.bind("<<TreeviewSelect>>", self._on_row_selected)

        # Column Headers
        self.tree.heading("#", text="#")
        self.tree.heading("name", text="Item Name")
        self.tree.heading("category", text="Category")
        self.tree.heading("quantity", text="Quantity")
        self.tree.heading("price", text="Price")
        self.tree.heading("status", text="Status")

        # Column Widths
        self.tree.column("#", width=60, anchor=tk.CENTER)
        self.tree.column("name", width=180, anchor=tk.W)
        self.tree.column("category", width=120, anchor=tk.W)
        self.tree.column("quantity", width=110, anchor=tk.CENTER)
        self.tree.column("price", width=100, anchor=tk.CENTER)
        self.tree.column("status", width=100, anchor=tk.CENTER)

        # Tag styling for low-stock rows
        self.tree.tag_configure("low_stock", background=self.warning_color, foreground="white")

        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        # Pack the scrollbar and treeview
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(fill=tk.BOTH, expand=True)

        # --- RIGHT SIDE: Add / Update Item Form ---
        form_frame = tk.Frame(main_frame, bg=self.main_color, bd=1, relief=tk.SOLID, padx=15, pady=15)
        form_frame.pack(side=tk.RIGHT, fill=tk.Y)

        # Form Title
        tk.Label(form_frame, text="Item Details", bg=self.main_color, font=("Arial", 12, "bold"), fg="white").pack(anchor=tk.W, pady=(0, 15))

        # Input Fields
        self._create_form_field(form_frame, "Item ID:")  
        self.id_var = tk.StringVar()
        self.id_entry = ttk.Entry(form_frame, width=25, textvariable=self.id_var, state="readonly")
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
        
        self._create_form_field(form_frame, "Price:")
        self.price_entry = ttk.Entry(form_frame, width=25)
        self.price_entry.pack(fill=tk.X, pady=(0, 10))


        self._create_form_field(form_frame, "Low-Stock Threshold:")
        self.threshold_entry = ttk.Entry(form_frame, width=25)
        self.threshold_entry.pack(fill=tk.X, pady=(0, 20))

        # CRUD Action Buttons
        btn_frame = tk.Frame(form_frame, bg=self.main_color)
        btn_frame.pack(fill=tk.X)
        
        tk.Button(btn_frame, text="Add Item", bg="#16a34a", fg="white", font=("Arial", 10, "bold"), pady=5, command=self.add_item).pack(fill=tk.X, pady=3)
        tk.Button(btn_frame, text="Update Selected", bg="#2563eb", fg="white", font=("Arial", 10, "bold"), pady=5 , command=self.update_item).pack(fill=tk.X, pady=3)
        tk.Button(btn_frame, text="Delete Selected", bg="#dc2626", fg="white", font=("Arial", 10, "bold"), pady=5, command=self.delete_item).pack(fill=tk.X, pady=3)
        ttk.Button(btn_frame, text="Clear Form", command=self.clear_form).pack(fill=tk.X, pady=(8, 0))

    # ==========================================
    # 3. BOTTOM BAR: Quick Increment / Decrement
    # ==========================================
    def _build_bottom_bar(self):
        bottom_frame = tk.Frame(self.root, bg=self.main_color, bd=1, relief=tk.SOLID, padx=15, pady=10)
        bottom_frame.pack(fill=tk.X, padx=20, pady=(0, 15))

        # Quick Stock Adjust Section
        tk.Label(
            bottom_frame, 
            text="Quick Stock Adjust (Select an item above):", 
            bg=self.main_color, 
            fg="white",
            font=("Arial", 10, "bold")
        ).pack(side=tk.LEFT)

        tk.Button(
            bottom_frame, 
            text="➖ Decrement (-1)", 
            bg="#f59e0b", 
            fg="white", 
            font=("Arial", 10, "bold"), 
            padx=10,
            command=self.decrement_quantity
        ).pack(side=tk.LEFT, padx=10)

        tk.Button(
            bottom_frame, 
            text="➕ Increment (+1)", 
            bg="#0d9488", 
            fg="white", 
            font=("Arial", 10, "bold"), 
            padx=10,
            command=self.increment_quantity
        ).pack(side=tk.LEFT)

    # Helper to keep form labels neat
    def _create_form_field(self, parent, label_text):
        tk.Label(parent, text=label_text, bg=self.main_color, font=("Arial", 9, "bold"), fg="white").pack(anchor=tk.W, pady=(0, 2))

    # Visual placeholder data so you can see how the table looks
    def load_items(self):
       
        
        # 1. Clear old rows from the table
        for row in self.tree.get_children():
            self.tree.delete(row)

        # 2. Get all items from the database
        manager = inventoryManager.InventoryManager()
        items = manager.get_all_items()
        iid = enumerate(items, start=1)  
        for display_id, item in iid:
            
            item_id, name, category, quantity, price,low_stock_threshold = item
           
            status = "LOW STOCK" if quantity < low_stock_threshold else "OK"
            self.tree.insert(
                "",
                tk.END,
                iid=str(item_id),
                values=(display_id, name, category, quantity, price, status, low_stock_threshold),
            )
 
        self.load_warning_alert()  # Update the low-stock alert after loading items

    def add_item(self):
            # 1. Read what the user typed
            name = self.name_entry.get().strip()
            category = self.category_combo.get().strip()
            qty_text = self.qty_entry.get().strip()
            threshold_text = self.threshold_entry.get().strip()

            # 2. Check the input
            if name == "":
                messagebox.showerror("Error", "Item Name is required")
                return
            if not qty_text.isdigit():
                messagebox.showerror("Error", "Quantity must be a whole number")
                return
            if not threshold_text.isdigit():
                messagebox.showerror("Error", "Low Stock Threshold must be a whole number")
                return

            # 3. Save to the database
            manager = inventoryManager.InventoryManager()
            manager.add_item(name, category, int(qty_text), 0.0, int(threshold_text))

            # 4. Refresh the table and clear the form
            self.load_items()
            self.clear_form()
            messagebox.showinfo("Success", f"'{name}' added!")


    def update_item(self):
        item_id = self._get_selected_item_id()
        name = self.name_entry.get().strip()
        category = self.category_combo.get().strip()
        qty_text = self.qty_entry.get().strip()
        price_text = self.price_entry.get().strip()
        if item_id is None:
            messagebox.showerror("Error", "Select the item to update from the table first")
            return
        elif not name:
            messagebox.showerror("Error", "Item Name is required")
            return
        elif not qty_text.isdigit() or int(qty_text) < 0:
            messagebox.showerror("Error", "Quantity must be a whole number")
            return
        elif not price_text.replace('.', '', 1).isdigit() or float(price_text) < 0:
            messagebox.showerror("Error", "Price must be a valid number")
            return

        qty = int(qty_text)
        price = "${:.2f}".format(float(price_text))
        threshold_text = self.threshold_entry.get().strip()
        if not threshold_text.isdigit():
            messagebox.showerror("Error", "Low Stock Threshold must be a whole number")
            return
        low_stock_threshold = int(threshold_text)
        manager = inventoryManager.InventoryManager()
        manager.update_item(item_id, name, category, qty, price, low_stock_threshold)
        self.load_items()
        self.clear_form()
        self.load_warning_alert()
        messagebox.showinfo("Success", f"'{name}' updated!")
        
    def delete_item(self):
        item_id = self._get_selected_item_id()
        if item_id is None:
            messagebox.showerror("Error", "Select the item to delete from the table first")
            return

        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this item?")
        if confirm:
            manager = inventoryManager.InventoryManager()
            manager.delete_item(item_id)
            self.load_items()
            self.clear_form()
            self.load_warning_alert()
            messagebox.showinfo("Deleted", "Item deleted successfully.")
            
    def increment_quantity(self):
        item_id = self._get_selected_item_id()
        if item_id is None:
            messagebox.showerror("Error", "Select the item to increment from the table first")
            return

        manager = inventoryManager.InventoryManager()
        # Fetch current quantity
        items = manager.get_all_items()
        for item in items:
            if item[0] == item_id:
                current_qty = item[3]
                break
        else:
            messagebox.showerror("Error", "Item not found in database")
            return

        new_qty = current_qty + 1
        manager.update_item(item_id, self.name_entry.get(), self.category_combo.get(), new_qty, float(self.price_entry.get().replace("$", "")), int(self.threshold_entry.get()))
        self.load_items()
        self.clear_form()
        self.load_warning_alert()
        
    def decrement_quantity(self):
        item_id = self._get_selected_item_id()
        if item_id is None:
            messagebox.showerror("Error", "Select the item to decrement from the table first")
            return

        manager = inventoryManager.InventoryManager()
        # Fetch current quantity
        items = manager.get_all_items()
        for item in items:
            if item[0] == item_id:
                current_qty = item[3]
                break
        else:
            messagebox.showerror("Error", "Item not found in database")
            return

        if current_qty <= 0:
            messagebox.showerror("Error", "Quantity cannot go below zero")
            return

        new_qty = current_qty - 1
        manager.update_item(item_id, self.name_entry.get(), self.category_combo.get(), new_qty, float(self.price_entry.get().replace("$", "")), int(self.threshold_entry.get()))
        self.load_items()
        self.clear_form()
        self.load_warning_alert()
        
        
    def load_warning_alert(self):
        manager = inventoryManager.InventoryManager()
        items = manager.get_all_items()
        low_stock_count = sum(1 for item in items if item[3] < item[5])  # Compare quantity with low_stock_threshold

        if low_stock_count > 0:
            self.alert_label.config(text=f"Low Stock Alert: {low_stock_count} item(s) below threshold!", bg=self.warning_color)
        else:
            self.alert_label.config(text="All items are sufficiently stocked.", bg=self.main_color)
               
    def clear_form(self):
        
        # Removes all text from the form fields and resets the category dropdown
        self.id_var.set("")
        self.name_entry.delete(0, tk.END)
        self.category_combo.set("")
        self.qty_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)
        self.threshold_entry.delete(0, tk.END)

    def _get_selected_item_id(self):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0], "values")
            if values:
                try:
                    return int(selected[0])
                except (TypeError, ValueError):
                    return None

        item_id = self.id_entry.get().strip()
        if item_id:
            try:
                return int(item_id)
            except ValueError:
                return None
        return None
    
    
    # Gets item details from selected row displays it on fields.
    def _on_row_selected(self, event=None):
        selected = self.tree.selection()  # Get selected row IDs
        if not selected:
            return  # Ignore empty selection state

        values = self.tree.item(selected[0], "values")  # Read row column values
        display_id, name, category, quantity, price, _status, low_stock_threshold = values
        item_id = int(selected[0])  # Uses treeview ID as actual ID
        self.clear_form()  # Reset old form entries first
        self.id_var.set(str(item_id))  # Populate ID field
        self.name_entry.insert(0, name)  # Populate name field
        self.category_combo.set(category)  # Select matching category
        self.qty_entry.insert(0, quantity)  # Populate quantity field
        price_value = price.replace("$", "")  # Remove $ for display
        self.price_entry.insert(0, price_value)  # Populate price field
        self.threshold_entry.insert(0, low_stock_threshold)  # Populate threshold field
    
    def search(self):
        query = self.search_entry.get().strip()
        criteria = self.search_by_combo.get()  # Get the selected criteria

        if not query:
            messagebox.showerror("Error", "Please enter a search query.")
            return

        manager = inventoryManager.InventoryManager()
        results = manager.search_item(query, criteria)

        self.tree.delete(*self.tree.get_children())  # Clear current table rows
        for display_id, item in enumerate(results, start=1):
            item_id, name, category, quantity, price, low_stock_threshold = item
            status = "LOW STOCK" if quantity < low_stock_threshold else "OK"
            tags = ("low_stock",) if status == "LOW STOCK" else ()
            self.tree.insert("", tk.END, iid=str(item_id), values=(display_id, name, category, quantity, price,  status,low_stock_threshold), tags=tags)
       
        
    def reset_search(self):
        self.search_entry.delete(0, tk.END)  # Clear search input
        self.search_by_combo.current(1)  # Reset to default "Name"
        self.load_items()  # Reload all items into the table    
            
if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryFrontend(root)
    root.mainloop()
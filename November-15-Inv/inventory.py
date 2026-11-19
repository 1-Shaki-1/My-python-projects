import tkinter as tk

class Inventory:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Inventory Management")
        self.window.geometry("1280x720")
        self.window.configure(bg="#050138")
        
        
        self.titleframe = tk.Frame(self.window, bg="#FFFFFF",borderwidth=5, relief="solid")
        self.titleframe.pack(padx=10, pady=10)
        
        self.title_label = tk.Label(self.titleframe, text="Inventory Management", fg="white", bg="#050138", font=("Arial", 36, "bold"))
        self.title_label.pack(padx=10, pady=10, fill=tk.X)
        
        self.subtitle_label = tk.Label(self.titleframe, text="Manage your inventory efficiently", fg="white", bg="#050138", font=("Arial", 18))
        self.subtitle_label.pack(padx=10, pady=5, fill=tk.X)
        
       
        
        
        self.inventory_frame = tk.Frame(self.window, bg="#000000", borderwidth=5, relief="solid")
        self.inventory_frame.pack(padx=20, pady=20, fill=tk.BOTH, expand=True)
        
        
        

invWindow = Inventory()
invWindow.window.mainloop()
import tkinter as tk

class Inventory:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Inventory Management")
        self.window.geometry("1920x1080")

invWindow = Inventory()
invWindow.window.mainloop()
import customtkinter as ctk

from ui.main_window import MainWindow
from databse import create_tables

def main():
    #crear base de datos
    create_tables()
    # configuración global de la app.
    ctk.set_appearance_mode("dark") # modo oscuro
    ctk.set_default_color_theme("blue")
    
    
    app = MainWindow()
    app.mainloop()
    
if __name__ == "__main__":
    main()
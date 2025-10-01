# main.py
import tkinter as tk
from tkinter import messagebox

from ui.main_window import Main_window
from db.connection import obtener_conexion

#deberia estar en carpeta db 
def verificar_conexion():
    conexion = obtener_conexion()
    if conexion:
        print("Conexión exitosa a la base de datos.")
        conexion.close()
    else:
        messagebox.showerror("Error", "No se pudo conectar a la base de datos.")

def main(): 

    verificar_conexion()

    app = Main_window()
    app.mainloop()

if __name__ == "__main__":
    main()

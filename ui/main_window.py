# ui/main_window.py
import tkinter as tk

from tkinter import ttk
from ui.frame_buy import ComprasFrame
from ui.frame_pediddos import pedidosFrame
from ui.frame_caja import cajaFrame

class Main_window(tk.Tk  ):
    def __init__(self):
        super().__init__() 
        self.title("Sistema de Pizzería")
        self.geometry("1000x600")
        self.resizable(False, False)

        self._crear_layout_general()
        self._crear_menu_lateral()
        self._crear_contenedor_derecho()

        self.mostrar_inicio()
    #pre 
    #pos
    def _crear_layout_general(self):
        # Definir proporción de columnas
        self.grid_columnconfigure(0, weight=1, minsize=200)   # Menú lateral
        self.grid_columnconfigure(1, weight=4)                # Área de contenido
        self.grid_rowconfigure(0, weight=1)
    #pre 
    #pos
    def _crear_menu_lateral(self):
        self.menu_lateral = tk.Frame(self, bg="#2c3e50")
        self.menu_lateral.grid(row=0, column=0, sticky="nsew")

        opciones = [
            ("cajas", self.view_box),
            ("Compras", self.mostrar_compras),
            ("Productos", self.mostrar_productos),
            ("Pedidos",self.pedidos),
            ("Salir", self.quit)
        ]
    #pre 
    #pos
        for texto, accion in opciones:
            boton = tk.Button(
                self.menu_lateral,
                text=texto,
                command=accion,
                bg="#34495e",
                fg="white",
                relief="flat",
                anchor="w",
                padx=20
            )
            boton.pack(fill="x", pady=5)
    #pre 
    #pos
    def _crear_contenedor_derecho(self):
        self.area_contenido = tk.Frame(self, bg="white")
        self.area_contenido.grid(row=0, column=1, sticky="nsew")
    #pre 
    #pos
    def _limpiar_area_contenido(self):
        for widget in self.area_contenido.winfo_children():
            widget.destroy()
    #pre 
    #pos
    def mostrar_inicio(self):
        self._limpiar_area_contenido()
        ttk.Label(self.area_contenido, text="Inicio", font=("Arial", 20)).pack(pady=30)
#----------------------------------------------------------------------------------------
    #pre:
    #pos:
    def mostrar_compras(self):
        self._limpiar_area_contenido()
        windows_bur = ComprasFrame(self.area_contenido)
        windows_bur.pack()
 
#----------------------------------------------------------------------------------------
    #pre 
    #pos
    def view_box(self):
        self._limpiar_area_contenido() 
        windows_bur = cajaFrame(self.area_contenido)
        windows_bur.pack()
#----------------------------------------------------------------------------------------
    #pre 
    #pos
    def mostrar_productos(self):
        self._limpiar_area_contenido()
        ttk.Label(self.area_contenido, text="Gestión de Productos", font=("Arial", 20)).pack(pady=30)
    #
    #
#----------------------------------------------------------------------------------------
    def pedidos(self):
        self._limpiar_area_contenido()
        windows_bur = pedidosFrame(self.area_contenido)
        windows_bur.pack()

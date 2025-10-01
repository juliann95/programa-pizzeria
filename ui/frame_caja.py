import tkinter as tk
from tkinter import ttk

class cajaFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)

        # Configurar el grid principal (2x2)
        self.grid_rowconfigure(0, weight=3)   # fila superior
        self.grid_rowconfigure(1, weight=2)   # fila inferior
        self.grid_columnconfigure(0, weight=2) # columna izquierda
        self.grid_columnconfigure(1, weight=3) # columna derecha

        # --- Treeview (lista con 3 columnas) ---
        self.tree = ttk.Treeview(self, columns=("col1", "col2", "col3"), show="headings")
        self.tree.heading("col1", text="fecha")
        self.tree.heading("col2", text="movimiento")
        self.tree.heading("col3", text="total ")

        # Scrollbar para la lista
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)

        # Ubicar Treeview y Scroll
        self.tree.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
        scrollbar.grid(row=1, column=0, sticky="nse", pady=5)

        # --- Frame para botones ---
        botones_frame = ttk.Frame(self)
        botones_frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)

        # Crear 8 botones cuadrados (2x4) 
        botones_frame.grid_rowconfigure(0, weight=1) 
        botones_frame.grid_columnconfigure(0, weight=1)
        botones_frame.grid_columnconfigure(1, weight=1)
        botones_frame.grid_columnconfigure(2, weight=1)
        

        btn = ttk.Button(botones_frame, text="abrir")
        btn.grid(row=0, column=0, sticky="nsew", padx=2, pady=2)

        btn = ttk.Button(botones_frame, text="cerrar")
        btn.grid(row=0, column=1, sticky="nsew", padx=2, pady=2)

        btn = ttk.Button(botones_frame, text="nn ")
        btn.grid(row=0, column=2, sticky="nsew", padx=2, pady=2)

        # El resto del espacio (vacío por ahora)
        placeholder = ttk.Label(self, text="(Espacio vacío)")
        placeholder.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)

""" 
# --- Ejemplo de uso ---
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("800x600")

    compras = ComprasFrame(root) 

    root.mainloop()"""
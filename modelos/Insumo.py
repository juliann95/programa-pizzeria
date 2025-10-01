#insumo es un es un producto con el cual el programa entiende como materia prima
from db.connection import obtener_conexion 

class Insumo:
    def __init__(self ,nombre): 
        self.id_insumo #(PK)
        self.nombre
        self.unidad_medida #(ej. kg, litro, unidad)
        self.activo     #true o false
    #pre:
    #pos: 
    def Insumo(self,nombre,unidad_medida,activo):

        self.nombre = nombre
        self.unidad = unidad_medida 
        self.activo = activo
        self.id_insumo = crear_insumo()

    def crear_insumo(self):
        conn = obtener_conexion()
        conn.execute ("""
                INSERT INTO Insumos (Nombre, UnidadMedida, Activo)
                VALUES (?, ?, ?)
                """,
                (self.nombre, self.unidad, self.activo)
            )
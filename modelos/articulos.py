from db.connection import obtener_conexion

class articulo:
    def __init__(self,name):
        self.name = name
        self.id_articulo
        self.descripcion 
        self.precio 
        self.tipo  
        self.active  
    #pre:precio nombre y tipo
    #ingresar articulo en la bbdd
    def crear_articulo(self,nombre,precio):
        #

        print("carga Articulo")
#----------------------------------------------------------
    
    #pre:
    #pos:
    def get_precio(id_articulo):
        return #devolver precio
#----------------------------------------------------------
    #pre:
    #pos:
    def eliminar_articulo(self, id):

        return 0
#----------------------------------------------------------
#----------------------------------------------------------
    #pre:
    #pos:
    def modificar_precio(self,id_art,precio):
        conn = obtener_conexion()
        
        conn.execute("UPDATE Articulos SET precio = $ where id_articulo = $",precio,id_art)


        
        
        
        

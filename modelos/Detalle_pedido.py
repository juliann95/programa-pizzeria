from db import db_get_precio_articulo

class Detalle_pedido:
    def __init__(self,id_detalle,id_pedido,id_articulo,cantidad):
        self.id_detalle = id_detalle #(PK) auto incremental
        self.id_pedido = id_pedido #(FK)
        self.id_articulo = id_articulo #(FK)
        self.cantidad = cantidad 
        self.precio_unitario # = precio_articulo(id_articulo) #depende del articulo
        self.subtotal = cantidad * self.precio_unitario #depende de la cantidad
    #pre:
    #pos: 
    #def modify(self):

    #def create(self):
   

    def set_precio_articulo(self):
        self.precio_unitario = db_get_precio_articulo(self.id_detalle) 

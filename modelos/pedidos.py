 
class Pedidos:
    def __init__(nombre):
        self.id_pedido  
        self.fecha_hora
        self.tipo_pedido #(delivery / takeaway / en local)
        self.total
        self.estado #(en preparación, entregado, cancelado, etc.)
        self.id_caja #(FK) → para relacionar con la caja del día
        self.id_usuario #(FK) → opcional
 
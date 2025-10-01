
from db.connection import obtener_conexion 
from db.precios import cerrar_monto_final
from datetime import datetime
 

class Caja:
    def __init__(self):
        self.id_caja  # (PK)
        self.date_apertura 
        self.date_cierre  
        self.monto_inicial
        self.monto_final #(se calcula o ingresa al cerrar)
        self.diferencia #(calculado: final - inicial - total de pedidos)
        self.estado = False


    #pre:
    #pos:
    def abrir_caja(self,monto_apertura):

        self.date_apertura = datetime.now()# 
        self.monto_inicial = monto_apertura
        self.estado = True


#----------------------------------------------------------------------------------------------
    #pre:
    #pos:llamo a todos los id_pedidos y sumos los totales 
#----------------------------------------------------------------------------------------------
    #pre:
    #pos:llamo a todos los id_pedidos y sumos los totales

#----------------------------------------------------------------------------------------------
    #pre:
    #pos:
    def cerrar_caja(self):
        self.hora_cierre = datetime.now()#buscar funcion 
        self.monto_final = cerrar_monto_final()

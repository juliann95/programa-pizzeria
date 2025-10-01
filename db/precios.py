from connection import obtener_conexion
#pre: 
#pos: 
def db_get_precio_articulo(id_detail):
    conn = obtener_conexion()
    detail = []
    try:
        cursor = conn.cursor()
        cursor.execute(  
            "SELECT  Precio FROM Articulos WHERE Codigo = ?",
            (id_detail,)
        )
        row = cursor.fetchone()
        
 
    except Exception as e:
        print("Error obteniendo artículo:", e)
        return None
    finally:
        conn.close()

    return detail 
#pre: id_caja 
def cerrar_monto_final(id_caja):
    monto_final = 0
    try:
        coneccion = obtener_conexion()
        cursor = coneccion.cursor()
        cursor = cursor.execute("SELECT total from Pedidos where id_caja = $",id_caja)
        for fila in cursor.fetchall():
            print(fila)
            monto_final += fila   
    except Exception as e:
        print("error al sumar el monto final: ",e)
        return None
    finally :
        coneccion.close()
    return monto_final
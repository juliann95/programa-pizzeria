# db/conexion.py
import pyodbc
from config.db_config import DB_CONFIG

def obtener_conexion():
    try:
        conn_str = (
            f"DRIVER={{{DB_CONFIG['driver']}}};"
            f"SERVER={DB_CONFIG['server']};"
            f"DATABASE={DB_CONFIG['database']};"
            f"Trusted_Connection ={DB_CONFIG['Trusted_Connection']}"
            #f"UID={DB_CONFIG['uid']};"
            #f"PWD={DB_CONFIG['pwd']}"
        )
        conexion = pyodbc.connect(conn_str)
        return conexion
    except pyodbc.Error as e:
        print("Error de conexión a la base de datos:", e)
        return None
 
def close_connection(conn):
    conn.close()
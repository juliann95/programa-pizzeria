 # config/db_config.py

DB_CONFIG = {

    'driver': 'SQL Server',
    'server': 'DESKTOP-G99JP5Q\MSSQLSERVER01',   # Cambiá según tu caso
    'database': 'Pizza_Music',
    'Trusted_Connection':'yes;'
     
    #'uid': 'tu_usuario',   # O podés usar trusted_connection si usás autenticación de Windows
    #'pwd': 'tu_contraseña 
}
""" 
try:
    server = "DESKTOP-G99JP5Q\MSSQLSERVER01" 
    dir_bbdd = f'DRIVER={{SQL Server}};SERVER={server};DATABASE={database};trusted_Connection = yes'
    connection = pyodbc.connect( dir_bbdd)
    # connection = pyodbc.connect('DRIVER={SQL Server};SERVER=USKOKRUM2010;DATABASE=django_api;Trusted_Connection=yes;')
    print("Conexión exitosa.")
    cursor = connection.cursor()
    cursor.execute("SELECT @@version;")
    row = cursor.fetchone()
    print("Versión del servidor de SQL Server: {}".format(row))
    cursor.execute("SELECT Nombre_Delivery , COUNT(Nombre_Delivery) as delivery  from ComandasDelivery where YEAR(FechaEntrega) = 2024 and MONTH(FechaEntrega) = 10 and DAY(FechaEntrega)= 26 and DATEPART(HOUR,HoraEntrega) > 17group by Nombre_Deliveryorder by delivery desc;")
    rows = cursor.fetchall()
    for row in rows:
        print(row)
except Exception as ex:
    print("Error durante la conexión: {}".format(ex))
finally:
    connection.close()  # Se cerró la conexión a la BD.
    print("La conexión ha finalizado.")"""
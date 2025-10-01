programa para la una pizzeria 
    -tomar pedidos seleccionando los productos de la lista de articulos sumando a una lista de compras 
     al ganerar el pedido se suma a una caja del dia .
    -la caja tiene que tener id, monto inicial,monto final, diferencia,fecha y hora de apertura y cierre 
    
    modulo de produccion 
    se crea un articulo a partir de otros, receta
    de este mismo se calcula el costo por suma de articulos 

    modulo de carga
  
---------------------------------------------------------------------------------------------
Objetos principales (Entidades)
Artículo (Producto)
Pedido
Detalle de Pedido
Caja
Usuario

Usuario (opcional, para saber quién toma pedidos o abre la caja)

🗄️ Estructura de la base de datos
*******************************
1. Artículos
id_articulo (PK)
nombre
descripcion
precio
tipo (pizza, bebida, adicional, etc.)
activo (booleano para activar/desactivar del menú)
*******************************
2. Pedidos
id_pedido (PK)
fecha_hora
tipo_pedido (delivery / takeaway / en local)
total
estado (en preparación, entregado, cancelado, etc.)
id_caja (FK) → para relacionar con la caja del día
*******************************
id_usuario (FK) → opcional
3. Detalle_Pedido
id_detalle (PK)
id_pedido (FK)
id_articulo (FK)
cantidad
precio_unitario
subtotal
*******************************
4. Caja
id_caja (PK)
fecha_apertura
hora_apertura
fecha_cierre (nullable hasta cerrarse)
hora_cierre (nullable hasta cerrarse)
monto_inicial
monto_final (se calcula o ingresa al cerrar)
diferencia (calculado: final - inicial - total de pedidos)
estado (abierta / cerrada)
*******************************
5. Usuario (opcional)
id_usuario (PK)
nombre
rol (admin / cajero / mozo)
activo
*********************************************************************************************
*********************************************************************************************
🔁 Relaciones entre entidades
Un Pedido tiene muchos Detalles de Pedido

Un Detalle de Pedido pertenece a un solo Pedido y a un solo Artículo

Una Caja puede tener muchos Pedidos

Un Usuario puede registrar muchos Pedidos y abrir/cerrar Cajas
*********************************************************************************************
*********************************************************************************************
6. Insumo
id_insumo (PK)
nombre
unidad_medida (ej. kg, litro, unidad)
activo
stock_actual (opcional, si querés controlar stock)
*******************************
7. Compra
id_compra (PK)
fecha_hora
proveedor
total
*******************************
8. Detalle_Compra
id_detalle (PK)
id_compra (FK)
id_insumo (FK)
cantidad
precio_unitario
subtotal
*******************************
9. Receta
id_receta (PK)
id_articulo (FK) → producto final creado (ej: pizza mozzarella)
costo_total (calculado)
10. Detalle_Receta
id_detalle_receta (PK)
id_receta (FK)
id_insumo (FK)
cantidad_utilizada
costo_unitario (último precio comprado o promedio)
subtotal (calculado: cantidad x costo)
****************************************************************************************************************************
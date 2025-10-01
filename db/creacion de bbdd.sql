

CREATE DATABASE Pizza_Music;
GO

USE Pizza_Music;
GO

-- Tabla de usuarios (opcional)
CREATE TABLE Usuarios (
    id_usuario INT IDENTITY PRIMARY KEY,
    nombre NVARCHAR(100),
    rol NVARCHAR(50),
    activo BIT DEFAULT 1
);

-- Tabla de artículos (productos vendidos)
CREATE TABLE Articulos (
    id_articulo INT IDENTITY PRIMARY KEY,
    nombre NVARCHAR(100),
    descripcion NVARCHAR(255),
    precio DECIMAL(10, 2),
    tipo NVARCHAR(50),
    activo BIT DEFAULT 1
);

-- Tabla de caja
CREATE TABLE Caja (
    id_caja INT IDENTITY PRIMARY KEY,
    fecha_apertura DATE,
    hora_apertura TIME,
    fecha_cierre DATE NULL,
    hora_cierre TIME NULL,
    monto_inicial DECIMAL(10, 2),
    monto_final DECIMAL(10, 2) NULL,
    diferencia DECIMAL(10, 2) NULL,
    estado NVARCHAR(20) DEFAULT 'abierta'
);

-- Tabla de pedidos
CREATE TABLE Pedidos (
    id_pedido INT IDENTITY PRIMARY KEY,
    fecha_hora DATETIME,
    tipo_pedido NVARCHAR(50),
    total DECIMAL(10, 2),
    estado NVARCHAR(50),
    id_caja INT FOREIGN KEY REFERENCES Caja(id_caja),
    id_usuario INT FOREIGN KEY REFERENCES Usuarios(id_usuario)
);

-- Detalle de pedido
CREATE TABLE Detalle_Pedido (
    id_detalle INT IDENTITY PRIMARY KEY,
    id_pedido INT FOREIGN KEY REFERENCES Pedidos(id_pedido),
    id_articulo INT FOREIGN KEY REFERENCES Articulos(id_articulo),
    cantidad INT,
    precio_unitario DECIMAL(10, 2),
    subtotal DECIMAL(10, 2)
);

-- Tabla de insumos
CREATE TABLE Insumos (
    id_insumo INT IDENTITY PRIMARY KEY,
    nombre NVARCHAR(100),
    unidad_medida NVARCHAR(20),
    activo BIT DEFAULT 1,
    stock_actual DECIMAL(10, 2) DEFAULT 0
);

-- Compras de insumos
CREATE TABLE Compras (
    id_compra INT IDENTITY PRIMARY KEY,
    fecha_hora DATETIME,
    proveedor NVARCHAR(100),
    total DECIMAL(10, 2)
);

-- Detalle de compras
CREATE TABLE Detalle_Compra (
    id_detalle INT IDENTITY PRIMARY KEY,
    id_compra INT FOREIGN KEY REFERENCES Compras(id_compra),
    id_insumo INT FOREIGN KEY REFERENCES Insumos(id_insumo),
    cantidad DECIMAL(10, 2),
    precio_unitario DECIMAL(10, 2),
    subtotal DECIMAL(10, 2)
);

-- Tabla de recetas (por artículo)
CREATE TABLE Recetas (
    id_receta INT IDENTITY PRIMARY KEY,
    id_articulo INT FOREIGN KEY REFERENCES Articulos(id_articulo),
    costo_total DECIMAL(10, 2)
);

-- Detalle de receta (insumos por receta)
CREATE TABLE Detalle_Receta (
    id_detalle_receta INT IDENTITY PRIMARY KEY,
    id_receta INT FOREIGN KEY REFERENCES Recetas(id_receta),
    id_insumo INT FOREIGN KEY REFERENCES Insumos(id_insumo),
    cantidad_utilizada DECIMAL(10, 2),
    costo_unitario DECIMAL(10, 2),
    subtotal DECIMAL(10, 2)
);

-- CREAR BASE DE DATOS
CREATE DATABASE DW_ADVENTUREWORKS2025;
GO

USE DW_ADVENTUREWORKS2025;
GO

-- DIMENSION TIEMPO
CREATE TABLE Dim_Tiempo (
    id_tiempo INT PRIMARY KEY,
    fecha DATE,
    anio INT,
    mes INT,
    nombre_mes VARCHAR(20),
    trimestre INT
);

-- DIMENSION TERRITORIO
CREATE TABLE Dim_Territorio (
    id_territorio INT PRIMARY KEY,
    pais VARCHAR(50),
    region VARCHAR(50),
);

-- DIMENSION CLIENTE
CREATE TABLE Dim_Cliente (
    id_cliente INT PRIMARY KEY,
    nombre VARCHAR(100),
    tipo_cliente VARCHAR(50),
    ciudad VARCHAR(50)
);

-- DIMENSIONES PRODUCTO (SNOWFLAKE)

-- CATEGORIA
CREATE TABLE Dim_Categoria (
    id_categoria INT PRIMARY KEY,
    nombre_categoria VARCHAR(100)
);

-- SUBCATEGORIA
CREATE TABLE Dim_Subcategoria (
    id_subcategoria INT PRIMARY KEY,
    nombre_subcategoria VARCHAR(100),
    id_categoria INT,
    CONSTRAINT FK_Subcategoria_Categoria 
        FOREIGN KEY (id_categoria) 
        REFERENCES Dim_Categoria(id_categoria)
);

-- PRODUCTO
CREATE TABLE Dim_Producto (
    id_producto INT PRIMARY KEY,
    nombre_producto VARCHAR(100),
    id_subcategoria INT,
    CONSTRAINT FK_Producto_Subcategoria 
        FOREIGN KEY (id_subcategoria) 
        REFERENCES Dim_Subcategoria(id_subcategoria)
);

-- TABLA DE HECHOS
CREATE TABLE Hechos_Ventas (
    id_venta VARCHAR(50) PRIMARY KEY,
    id_producto INT,
    id_cliente INT,
    id_tiempo INT,
    id_territorio INT,
    cantidad INT,
    total_venta DECIMAL(10,2),
    descuento DECIMAL (5,2),

    CONSTRAINT FK_Fact_Producto 
        FOREIGN KEY (id_producto) 
        REFERENCES Dim_Producto(id_producto),

    CONSTRAINT FK_Fact_Cliente 
        FOREIGN KEY (id_cliente) 
        REFERENCES Dim_Cliente(id_cliente),

    CONSTRAINT FK_Fact_Tiempo 
        FOREIGN KEY (id_tiempo) 
        REFERENCES Dim_Tiempo(id_tiempo),

    CONSTRAINT FK_Fact_Territorio 
        FOREIGN KEY (id_territorio) 
        REFERENCES Dim_Territorio(id_territorio)
);


-- =========================================
-- BASE DE DATOS: Tienda de Computadoras (versión optimizada)
-- =========================================

DROP DATABASE IF EXISTS tienda_computadoras;
CREATE DATABASE tienda_computadoras;
USE tienda_computadoras;

-- CLIENTES
CREATE TABLE clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    telefono VARCHAR(20),
    correo VARCHAR(100) UNIQUE,
    direccion VARCHAR(255),
    fecha_contratacion DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- PROVEEDORES
CREATE TABLE proveedores (
    id_proveedor INT AUTO_INCREMENT PRIMARY KEY,
    nombre_empresa VARCHAR(150) NOT NULL,
    contacto VARCHAR(100),
    telefono VARCHAR(20),
    correo VARCHAR(100),
    direccion VARCHAR(255)
);

-- EMPLEADOS
CREATE TABLE empleados (
    id_empleado INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    puesto VARCHAR(100),
    telefono VARCHAR(20),
    correo VARCHAR(100),
    fecha_contratacion DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- PRODUCTOS
CREATE TABLE productos (
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    descripcion TEXT,
    marca VARCHAR(100),
    categoria VARCHAR(100),
    precio_compra DECIMAL(10,2) NOT NULL,
    precio_venta DECIMAL(10,2) NOT NULL,
    stock INT DEFAULT 0,
    id_proveedor INT,
    FOREIGN KEY (id_proveedor) REFERENCES proveedores(id_proveedor)
        ON UPDATE CASCADE ON DELETE SET NULL
);

-- VENTAS
CREATE TABLE ventas (
    id_venta INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT,
    id_empleado INT,
    fecha_venta DATETIME DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(10,2) DEFAULT 0,
    FOREIGN KEY (id_cliente) REFERENCES clientes(id_cliente)
        ON UPDATE CASCADE ON DELETE SET NULL,
    FOREIGN KEY (id_empleado) REFERENCES empleados(id_empleado)
        ON UPDATE CASCADE ON DELETE SET NULL
);

CREATE TABLE detalle_venta (
    id_detalle INT AUTO_INCREMENT PRIMARY KEY,
    id_venta INT,
    id_producto INT,
    cantidad INT NOT NULL,
    precio_unitario DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL DEFAULT 0,
    FOREIGN KEY (id_venta) REFERENCES ventas(id_venta)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    FOREIGN KEY (id_producto) REFERENCES productos(id_producto)
        ON UPDATE CASCADE
        ON DELETE SET NULL
);

DELIMITER $$
CREATE TRIGGER trg_detalle_venta_before_insert
BEFORE INSERT ON detalle_venta
FOR EACH ROW
BEGIN
    SET NEW.subtotal = NEW.cantidad * NEW.precio_unitario;
END$$
CREATE TRIGGER trg_detalle_venta_before_update
BEFORE UPDATE ON detalle_venta
FOR EACH ROW
BEGIN
    SET NEW.subtotal = NEW.cantidad * NEW.precio_unitario;
END$$
DELIMITER ;



-- =========================================
-- INSERTAR DATOS DE EJEMPLO
-- =========================================

INSERT INTO proveedores (nombre_empresa, contacto, telefono, correo, direccion)
VALUES
('TechDistribuidora', 'Ana Gómez', '555-1234', 'contacto@techdistrib.com', 'Zona 10, Ciudad de Guatemala'),
('CompuExpress', 'Luis Pérez', '555-5678', 'ventas@compuexpress.com', 'Zona 4, Ciudad de Guatemala'),
('Importaciones Digitales', 'Ricardo Molina', '555-8765', 'import@digimol.com', 'Zona 1, Ciudad de Guatemala'),
('Componentes GT', 'Sofía Herrera', '555-3344', 'sofia@componentesgt.com', 'Mixco, Guatemala');

INSERT INTO clientes (nombre, apellido, telefono, correo, direccion, fecha_contratacion)
VALUES
('Carlos', 'Ramírez', '555-9876', 'carlos.ramirez@gmail.com', 'Mixco, Guatemala', '2024-11-10'),
('María', 'López', '555-6543', 'maria.lopez@hotmail.com', 'Zona 11, Guatemala', '2024-12-01'),
('José', 'Hernández', '555-2222', 'jose.hernandez@gmail.com', 'Villa Nueva, Guatemala', '2025-01-15'),
('Lucía', 'García', '555-7777', 'lucia.garcia@yahoo.com', 'Amatitlán, Guatemala', '2025-02-20'),
('Andrés', 'Méndez', '555-9999', 'andres.mendez@outlook.com', 'Zona 18, Guatemala', '2025-03-05');

INSERT INTO empleados (nombre, apellido, puesto, telefono, correo, fecha_contratacion)
VALUES
('Jorge', 'Hernández', 'Vendedor', '555-7890', 'jorge.h@tienda.com', '2023-07-12'),
('Lucía', 'Morales', 'Cajera', '555-3210', 'lucia.m@tienda.com', '2024-02-01'),
('Pablo', 'Gómez', 'Gerente', '555-5555', 'pablo.g@tienda.com', '2022-05-23');

INSERT INTO productos (nombre, descripcion, marca, categoria, precio_compra, precio_venta, stock, id_proveedor)
VALUES
('Laptop HP Pavilion 15', 'Laptop Core i7, 16GB RAM, 512GB SSD', 'HP', 'Laptops', 6500.00, 8200.00, 10, 1),
('Mouse Logitech M185', 'Mouse inalámbrico óptico', 'Logitech', 'Accesorios', 80.00, 120.00, 50, 2),
('Teclado Mecánico Redragon Kumara', 'Teclado gamer retroiluminado RGB', 'Redragon', 'Periféricos', 300.00, 450.00, 25, 2),
('Monitor Samsung 27"', 'Monitor LED Full HD 75Hz', 'Samsung', 'Monitores', 1200.00, 1600.00, 15, 3),
('Disco Duro SSD Kingston 480GB', 'Unidad de estado sólido SATA3', 'Kingston', 'Almacenamiento', 350.00, 520.00, 40, 4),
('Memoria RAM Corsair 8GB DDR4', 'Módulo de memoria DDR4 3200MHz', 'Corsair', 'Componentes', 250.00, 380.00, 30, 4),
('Procesador Intel i5 12400F', '6 núcleos, 12 hilos, 4.4GHz', 'Intel', 'Procesadores', 1400.00, 1900.00, 20, 3),
('Tarjeta Gráfica RTX 3060 12GB', 'NVIDIA GeForce RTX 3060 GDDR6', 'ASUS', 'Tarjetas Gráficas', 3200.00, 4200.00, 12, 1);

INSERT INTO ventas (id_cliente, id_empleado, fecha_venta, total)
VALUES
(1, 1, '2025-05-01 10:30:00', 8440.00),
(2, 2, '2025-05-05 14:15:00', 2040.00),
(3, 1, '2025-06-10 16:45:00', 5800.00),
(4, 3, '2025-07-12 09:20:00', 9750.00),
(5, 2, '2025-08-01 11:00:00', 1420.00);

INSERT INTO detalle_venta (id_venta, id_producto, cantidad, precio_unitario)
VALUES
(1, 1, 1, 8200.00),
(1, 2, 2, 120.00),
(2, 3, 2, 450.00),
(2, 5, 2, 520.00),
(3, 7, 2, 1900.00),
(3, 6, 2, 380.00),
(4, 8, 2, 4200.00),
(4, 4, 1, 1600.00),
(5, 5, 2, 520.00);

SELECT * FROM clientes;
SELECT * FROM proveedores;
SELECT * FROM empleados;
SELECT * FROM productos;
SELECT * FROM ventas;
SELECT * FROM detalle_venta;


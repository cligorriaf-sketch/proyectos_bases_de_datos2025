-- Script SQL para crear base de datos de ejemplo
-- Ejecuta este script en MySQL Workbench

-- Crear base de datos
CREATE DATABASE IF NOT EXISTS mi_base_datos;
USE mi_base_datos;

-- Tabla de usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    edad INT,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    activo BOOLEAN DEFAULT TRUE
);

-- Tabla de productos
CREATE TABLE IF NOT EXISTS productos (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(200) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    categoria VARCHAR(100),
    stock INT DEFAULT 0,
    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla de ventas
CREATE TABLE IF NOT EXISTS ventas (
    id INT PRIMARY KEY AUTO_INCREMENT,
    usuario_id INT,
    producto_id INT,
    cantidad INT NOT NULL,
    precio_total DECIMAL(10,2) NOT NULL,
    fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
    FOREIGN KEY (producto_id) REFERENCES productos(id)
);

-- Tabla de empleados
CREATE TABLE IF NOT EXISTS empleados (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    departamento VARCHAR(100),
    salario DECIMAL(10,2),
    fecha_contratacion DATE
);

-- Insertar datos de ejemplo (solo si no existen)
INSERT IGNORE INTO usuarios (nombre, email, edad) VALUES
('Juan Pérez', 'juan.perez@email.com', 28),
('María García', 'maria.garcia@email.com', 34),
('Carlos López', 'carlos.lopez@email.com', 25),
('Ana Martínez', 'ana.martinez@email.com', 31),
('Luis Rodríguez', 'luis.rodriguez@email.com', 29);

INSERT IGNORE INTO productos (nombre, precio, categoria, stock) VALUES
('Laptop Dell XPS', 1299.99, 'Electrónicos', 15),
('iPhone 15', 999.99, 'Electrónicos', 25),
('Samsung Galaxy S24', 899.99, 'Electrónicos', 20),
('MacBook Pro', 1999.99, 'Electrónicos', 8),
('iPad Air', 599.99, 'Electrónicos', 12),
('AirPods Pro', 249.99, 'Accesorios', 30),
('Apple Watch', 399.99, 'Accesorios', 18),
('Teclado Mecánico', 89.99, 'Accesorios', 45);

INSERT IGNORE INTO empleados (nombre, apellido, departamento, salario, fecha_contratacion) VALUES
('Roberto', 'Silva', 'Ventas', 3500.00, '2023-01-15'),
('Elena', 'Vargas', 'Marketing', 3200.00, '2023-03-20'),
('Miguel', 'Torres', 'IT', 4500.00, '2022-11-10'),
('Sofia', 'Mendoza', 'Ventas', 3800.00, '2023-06-05'),
('Diego', 'Herrera', 'Recursos Humanos', 3000.00, '2023-02-28');

INSERT IGNORE INTO ventas (usuario_id, producto_id, cantidad, precio_total) VALUES
(1, 1, 1, 1299.99),
(2, 2, 1, 999.99),
(3, 3, 1, 899.99),
(1, 6, 2, 499.98),
(4, 4, 1, 1999.99),
(5, 5, 1, 599.99),
(2, 7, 1, 399.99),
(3, 8, 1, 89.99);

-- Verificar datos insertados
SELECT 'Usuarios:' as tabla, COUNT(*) as total FROM usuarios
UNION ALL
SELECT 'Productos:', COUNT(*) FROM productos
UNION ALL
SELECT 'Empleados:', COUNT(*) FROM empleados
UNION ALL
SELECT 'Ventas:', COUNT(*) FROM ventas;




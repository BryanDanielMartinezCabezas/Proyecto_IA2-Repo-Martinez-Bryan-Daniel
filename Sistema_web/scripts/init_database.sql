-- 1. Crear la base de datos
CREATE DATABASE IF NOT EXISTS parqueaton_db;
USE parqueaton_db;


CREATE TABLE IF NOT EXISTS parking_config (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nombre_parqueo VARCHAR(100) NOT NULL UNIQUE,
    espacios_totales INT NOT NULL,
    tarifa_por_hora DECIMAL(10, 2) NOT NULL
);


CREATE TABLE IF NOT EXISTS registros (
    id INT PRIMARY KEY AUTO_INCREMENT,          
    config_id INT NOT NULL,                     
    
    track_id VARCHAR(50) NOT NULL,              
    placa_texto VARCHAR(20) NOT NULL,          
    foto VARCHAR(100) NOT NULL,                 
    
    hora_entrada DATETIME NOT NULL,
    hora_salida DATETIME,                     
    
    tiempo_total_minutos INT,                   
    costo_total DECIMAL(10, 2),                 
    
    -- !estados!
    estado ENUM('pendiente', 'estacionado', 'en_salida', 'listo_para_pagar', 'pagado') NOT NULL,
    
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (config_id) REFERENCES parking_config(id)
);

-- 4. Insertar nuestra configuración 
INSERT INTO parking_config (nombre_parqueo, espacios_totales, tarifa_por_hora)
VALUES ('Parqueaton Maqueta', 4, 10.00) 
ON DUPLICATE KEY UPDATE 
    espacios_totales = 4,
    tarifa_por_hora = 10.00;

-- 5. Índices para velocidad
CREATE INDEX idx_track_id ON registros(track_id);
CREATE INDEX idx_placa ON registros(placa_texto);
CREATE INDEX idx_estado ON registros(estado);
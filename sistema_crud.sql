CREATE TABLE productos (
    id SERIAL PRIMARY KEY,
    nombre_producto VARCHAR(100) NOT NULL
);

CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    correo_electronico VARCHAR(150) NOT NULL
);

CREATE TABLE categorias (
    id SERIAL PRIMARY KEY,
    nombre_categoria VARCHAR(100) NOT NULL
);

INSERT INTO productos (nombre_producto) VALUES ('Laptop Dell');
INSERT INTO productos (nombre_producto) VALUES ('Mouse Inalámbrico');

INSERT INTO usuarios (correo_electronico) VALUES ('juan.perez@email.com');
INSERT INTO usuarios (correo_electronico) VALUES ('maria.gomez@email.com');

INSERT INTO categorias (nombre_categoria) VALUES ('Electrónica');
INSERT INTO categorias (nombre_categoria) VALUES ('Accesorios');

select * from categorias
CREATE DATABASE proyecto_api;

use proyecto_api;

CREATE TABLE geo(
    id INTEGER AUTO_INCREMENT,
    lat DECIMAL(10,7) NOT NULL,         -- latencia
    lng DECIMAL(10,7) NOT NULL,         -- longitud

    CONSTRAINT pk_geo PRIMARY KEY (id),
    CONSTRAINT uk_geo_lat_lng UNIQUE (lat, lng)
) COMMENT = 'Coordenadas de la direccion';

CREATE TABLE address(
    id INTEGER AUTO_INCREMENT,
    street VARCHAR(100) NOT NULL,       -- calle
    suite VARCHAR(50) NOT NULL,         -- numero
    city VARCHAR(80) NOT NULL,          -- ciudad
    zipcode VARCHAR(20) NOT NULL,       -- codigo postal
    id_geo INTEGER NOT NULL,

    CONSTRAINT pk_address PRIMARY KEY (id),
    CONSTRAINT fk_address_geo FOREIGN KEY (id_geo) REFERENCES geo (id)
) COMMENT = 'Direcciones de usuarios';

CREATE TABLE company(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    catch_phrase VARCHAR(255) NOT NULL, -- lema/eslogan
    bs VARCHAR(255) NOT NULL,           -- idk

    CONSTRAINT pk_company PRIMARY KEY (id)
) COMMENT = 'Empresas de usuarios';

CREATE TABLE users(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    username VARCHAR(25) NOT NULL,
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(30) NOT NULL,
    website VARCHAR(100) NOT NULL,
    id_address INTEGER NOT NULL,
    id_company INTEGER NOT NULL,

    CONSTRAINT pk_users PRIMARY KEY (id),
    CONSTRAINT uk_users_username UNIQUE (username),
    CONSTRAINT uk_users_email UNIQUE (email),
    CONSTRAINT fk_users_address FOREIGN KEY (id_address) REFERENCES address (id),
    CONSTRAINT fk_users_company FOREIGN KEY (id_company) REFERENCES company (id)
) COMMENT = 'Datos de usuarios de JsonPlaceholder';


CREATE TABLE posts(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(100) NOT NULL,
    body TEXT NOT NULL,
    userId  INTEGER NOT NULL,

    CONSTRAINT pk_posts PRIMARY KEY (id),
    CONSTRAINT fk_posts_users FOREIGN KEY (userId) REFERENCES users (id)
) COMMENT = 'Tabla de publicaciones de JSONPLACEHOLDER';

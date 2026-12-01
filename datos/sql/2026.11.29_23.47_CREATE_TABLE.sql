use proyecto_api;

-- Requiere posts
CREATE TABLE comments(
    id INTEGER AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL,
    body TEXT NOT NULL,
    id_post INTEGER NOT NULL,

    CONSTRAINT pk_comments PRIMARY KEY (id),
    CONSTRAINT fk_comments_posts FOREIGN KEY (id_post) REFERENCES posts (id)
) COMMENT = 'Tabla de comentarios de JSONPLACEHOLDER';

CREATE TABLE albums(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    id_user INTEGER NOT NULL,

    CONSTRAINT pk_albums PRIMARY KEY (id),
    CONSTRAINT fk_albums_users FOREIGN KEY (id_user) REFERENCES users (id)
) COMMENT = 'Tabla de álbumes de JSONPLACEHOLDER';

-- Requiere albums
CREATE TABLE photos(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    url VARCHAR(255) NOT NULL,
    thumbnail_url VARCHAR(255) NOT NULL,
    id_album INTEGER NOT NULL,

    CONSTRAINT pk_photos PRIMARY KEY (id),
    CONSTRAINT fk_photos_albums FOREIGN KEY (id_album) REFERENCES albums (id)
) COMMENT = 'Tabla de fotos de JSONPLACEHOLDER';

CREATE TABLE todos(
    id INTEGER AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    completed TINYINT(1) NOT NULL DEFAULT 0,
    id_user INTEGER NOT NULL,

    CONSTRAINT pk_todos PRIMARY KEY (id),
    CONSTRAINT fk_todos_users FOREIGN KEY (id_user) REFERENCES users (id)
) COMMENT = 'Tabla de tareas por hacer de JSONPLACEHOLDER';
# Proyecto: API JSONPlaceholder

Aplicación de consola en Python que consume la API pública
[JSONPlaceholder](https://jsonplaceholder.typicode.com) para practicar
solicitudes HTTP (GET, POST, PUT y DELETE) sobre sus seis recursos.

Organizada en capas: `auxiliares` (utilidades y constantes), `negocio`
(solicitudes a la API) y `presentacion` (interacción y tablas).

## Características

- Menú principal con los seis recursos de JSONPlaceholder.
- Submenú por recurso con `GET (todos)`, `GET por ID`, `POST`, `PUT` y `DELETE`.
- Validación de IDs, textos, correos y URLs.
- Resultados en tablas con [PrettyTable](https://pypi.org/project/prettytable/).
- Mensajes según el código HTTP de la respuesta (2xx).

## Requisitos

- Python 3.10 o superior
- [`requests`](https://pypi.org/project/requests/)
- [`prettytable`](https://pypi.org/project/prettytable/)

Las dependencias están en `requirements.txt`:

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate          # En fish: source .venv/bin/activate.fish
pip install -r requirements.txt
```

## Ejecución

```bash
python main.py
```

## Estructura del proyecto

```
api-jsonplaceholder/
├── auxiliares/
│   ├── mensajes.py        # Textos del menú
│   ├── menus.py           # Grupos de datos disponibles
│   ├── urls.py            # URLs de los recursos
│   ├── utilidades.py      # Solicitud y validación de entradas
│   └── validaciones.py    # Validación de correo y URL
├── negocio/
│   ├── negocio_albums.py
│   ├── negocio_comments.py
│   ├── negocio_photos.py
│   ├── negocio_posts.py
│   ├── negocio_todos.py
│   └── negocio_users.py
├── presentacion/
│   ├── menu_api.py
│   ├── presentacion_albums.py
│   ├── presentacion_comments.py
│   ├── presentacion_photos.py
│   ├── presentacion_posts.py
│   ├── presentacion_todos.py
│   └── presentacion_users.py
├── main.py
├── requirements.txt
└── README.md
```

| Archivo | Responsabilidad |
| --- | --- |
| `auxiliares/urls.py` | URLs de los recursos de la API |
| `auxiliares/menus.py` | Grupos del menú principal |
| `auxiliares/mensajes.py` | Textos reutilizables |
| `auxiliares/utilidades.py` | Solicitar enteros, textos, correos, URLs y S/N |
| `auxiliares/validaciones.py` | Validar correo y URL |
| `negocio/*.py` | Construir y enviar las solicitudes HTTP |
| `presentacion/*.py` | Pedir datos, validar IDs y mostrar resultados |
| `presentacion/menu_api.py` | Menú principal y submenús por recurso |
| `main.py` | Punto de entrada |

## Recursos soportados

| Recurso | Endpoint | Rango de ID | Campos principales |
| --- | --- | --- | --- |
| `posts` | `/posts` | 1 – 100 | `id`, `userId`, `title`, `body` |
| `comments` | `/comments` | 1 – 500 | `id`, `postId`, `name`, `email`, `body` |
| `albums` | `/albums` | 1 – 100 | `id`, `userId`, `title` |
| `photos` | `/photos` | 1 – 5000 | `id`, `albumId`, `title`, `url`, `thumbnailUrl` |
| `todos` | `/todos` | 1 – 200 | `id`, `userId`, `title`, `completed` |
| `users` | `/users` | 1 – 10 | `id`, `name`, `username`, `email`, `phone`, `website`, `address`, `company` |

## Operaciones por recurso

| Opción | Método | Descripción |
| --- | --- | --- |
| 1 | `GET` | Lista todos los registros |
| 2 | `GET /{id}` | Obtiene un registro por ID |
| 3 | `POST` | Crea un registro de prueba |
| 4 | `PUT /{id}` | Reemplaza un registro de prueba |
| 5 | `DELETE /{id}` | Elimina un registro de prueba |
| 6 | — | Vuelve al menú principal |

## Nota sobre JSONPlaceholder

JSONPlaceholder es una API de demostración: `POST`, `PUT` y `DELETE` responden
con códigos exitosos, pero **los cambios no se guardan**. Al consultar de nuevo,
se ve el dato original. La aplicación avisa que el cambio es simulado.
"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares import (
    avisar_cambio_simulado,
    detalle_http,
    respuesta_exitosa,
    solicitar,
)
from auxiliares.urls import posts_url


def get_posts(tabla: PrettyTable):
    """Carga todas las publicaciones en la tabla y la devuelve."""
    respuesta = solicitar("GET", posts_url)
    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["Id", "Id Usuario", "Título", "Contenido"]
        tabla.max_width = {
            "Id": 10,
            "Id Usuario": 10,
            "Título": 30,
            "Contenido": 100,
        }

        for post in respuesta.json():
            tabla.add_row([post["id"], post["userId"], post["title"], post["body"]])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió publicaciones.")
    else:
        print(f"No se pudieron obtener las publicaciones. {detalle_http(respuesta)}")

    return tabla


def get_post_by_id(post_id):
    """Obtiene una publicación por su ID."""
    respuesta = solicitar("GET", f"{posts_url}/{post_id}")
    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió la publicación {post_id}.")
    else:
        print(f"No se pudo obtener la publicación {post_id}. {detalle_http(respuesta)}")

    return None


def post_posts(user_id, title, body):
    """Crea una publicación asociada al usuario indicado."""
    post = {
        "userId": user_id,
        "title": title,
        "body": body,
    }
    respuesta = solicitar("POST", posts_url, json=post)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Publicación creada con éxito:")
        if respuesta.content:
            print(f"Info de la publicación: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo crear la publicación. {detalle_http(respuesta)}")


def update_post(post_id, user_id, title, body):
    """Actualiza los datos de una publicación existente."""
    post = {
        "userId": user_id,
        "title": title,
        "body": body,
    }
    respuesta = solicitar("PUT", f"{posts_url}/{post_id}", json=post)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Publicación actualizada con éxito:")
        if respuesta.content:
            print(f"Info de la publicación: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo actualizar la publicación {post_id}. {detalle_http(respuesta)}")


def delete_post(post_id):
    """Elimina la publicación indicada por su ID."""
    respuesta = solicitar("DELETE", f"{posts_url}/{post_id}")
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Publicación {post_id} eliminada con éxito.")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo eliminar la publicación {post_id}. {detalle_http(respuesta)}")

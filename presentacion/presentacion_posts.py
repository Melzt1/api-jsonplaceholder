"""Interfaz de usuario para las operaciones disponibles sobre posts."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares import (
    solicitar_entero_en_rango,
    solicitar_id_usuario,
    solicitar_texto,
)
from negocio import (
    delete_post,
    get_post_by_id,
    get_posts,
    post_posts,
    update_post,
)

ID_POST_MIN = 1
ID_POST_MAX = 100


def _solicitar_id_post():
    """Solicita un ID de publicación dentro del rango disponible."""
    return solicitar_entero_en_rango("Ingrese ID de la publicación", ID_POST_MIN, ID_POST_MAX)


def obtener_posts():
    """Consulta las publicaciones en negocio y las muestra en una tabla."""
    tabla_posts = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_posts = get_posts(tabla_posts)

    if len(tabla_posts.rows) > 0:
        print(tabla_posts)


def obtener_post_por_id():
    """Solicita un ID y muestra la publicación correspondiente."""
    id_post = _solicitar_id_post()
    post = get_post_by_id(id_post)
    if post is None:
        return

    tabla_post = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_post.field_names = ["Id", "Id Usuario", "Título", "Contenido"]
    tabla_post.add_row([
        post["id"],
        post["userId"],
        post["title"],
        post["body"],
    ])
    print(tabla_post)


def crear_post():
    """Solicita los datos requeridos y crea una publicación."""
    id_usuario = solicitar_id_usuario()
    titulo = solicitar_texto("Título de la Publicación: ")
    contenido = solicitar_texto("Contenido de la Publicación: ")

    post_posts(id_usuario, titulo, contenido)


def actualizar_post():
    """Solicita los datos de una publicación y actualiza sus campos."""
    id_post = _solicitar_id_post()
    id_usuario = solicitar_id_usuario()
    titulo = solicitar_texto("Nuevo título de la Publicación: ")
    contenido = solicitar_texto("Nuevo contenido de la Publicación: ")

    update_post(id_post, id_usuario, titulo, contenido)


def eliminar_post():
    """Solicita el ID de una publicación y la elimina."""
    id_post = _solicitar_id_post()
    delete_post(id_post)

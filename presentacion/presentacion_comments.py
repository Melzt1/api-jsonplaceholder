"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares import (
    solicitar_correo,
    solicitar_entero_en_rango,
    solicitar_texto,
)
from negocio import (
    delete_comment,
    get_comment_by_id,
    get_comments,
    post_comments,
    update_comment,
)

ID_COMENTARIO_MIN = 1
ID_COMENTARIO_MAX = 500
ID_PUBLICACION_MIN = 1
ID_PUBLICACION_MAX = 100


def _solicitar_id_comment():
    return solicitar_entero_en_rango("Ingrese ID del comentario", ID_COMENTARIO_MIN, ID_COMENTARIO_MAX)


def _solicitar_id_publicacion():
    return solicitar_entero_en_rango("Ingrese ID de la publicación", ID_PUBLICACION_MIN, ID_PUBLICACION_MAX)


def obtener_comments():
    tabla_comments = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comments = get_comments(tabla_comments)

    if len(tabla_comments.rows) > 0:
        print(tabla_comments)


def obtener_comment_por_id():
    id_comment = _solicitar_id_comment()
    comment = get_comment_by_id(id_comment)
    if comment is None:
        return

    tabla_comment = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_comment.field_names = ["Id", "Id Publicación", "Nombre", "Correo", "Contenido"]
    tabla_comment.add_row([
        comment["id"],
        comment["postId"],
        comment["name"],
        comment["email"],
        comment["body"],
    ])
    print(tabla_comment)


def crear_comment():
    id_publicacion = _solicitar_id_publicacion()
    nombre = solicitar_texto("Ingrese el Nombre: ")
    correo = solicitar_correo("Ingrese el Correo: ")
    contenido = solicitar_texto("Ingrese el contenido del comentario: ")

    post_comments(id_publicacion, nombre, correo, contenido)


def actualizar_comment():
    id_comment = _solicitar_id_comment()
    id_publicacion = _solicitar_id_publicacion()
    nombre = solicitar_texto("Ingrese el nuevo nombre: ")
    correo = solicitar_correo("Ingrese el nuevo Correo: ")
    contenido = solicitar_texto("Ingrese el nuevo contenido del comentario: ")

    update_comment(id_comment, id_publicacion, nombre, correo, contenido)


def eliminar_comment():
    id_comment = _solicitar_id_comment()
    delete_comment(id_comment)

from prettytable import PrettyTable

from auxiliares import (
    avisar_cambio_simulado,
    detalle_http,
    respuesta_exitosa,
    solicitar,
)
from auxiliares.urls import comments_url


def get_comments(tabla: PrettyTable):
    respuesta = solicitar("GET", comments_url)
    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["Id", "Id Publicación", "Nombre", "Correo", "Contenido"]
        tabla.max_width = {
            "Id": 10,
            "Id Publicación": 15,
            "Nombre": 30,
            "Correo": 50,
            "Contenido": 100,
        }

        for comment in respuesta.json():
            tabla.add_row([
                comment["id"],
                comment["postId"],
                comment["name"],
                comment["email"],
                comment["body"],
            ])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió comentarios.")
    else:
        print(f"No se pudieron obtener los comentarios. {detalle_http(respuesta)}")

    return tabla


def get_comment_by_id(comment_id):
    respuesta = solicitar("GET", f"{comments_url}/{comment_id}")
    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió el comentario {comment_id}.")
    else:
        print(f"No se pudo obtener el comentario {comment_id}. {detalle_http(respuesta)}")

    return None


def post_comments(post_id, name, email, body):
    comment = {
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    respuesta = solicitar("POST", comments_url, json=comment)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Comentario creado con éxito:")
        if respuesta.content:
            print(f"Info del comentario: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo crear el comentario. {detalle_http(respuesta)}")


def update_comment(comment_id, post_id, name, email, body):
    comment = {
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    respuesta = solicitar("PUT", f"{comments_url}/{comment_id}", json=comment)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Comentario actualizado con éxito:")
        if respuesta.content:
            print(f"Info del comentario: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo actualizar el comentario {comment_id}. {detalle_http(respuesta)}")


def delete_comment(comment_id):
    respuesta = solicitar("DELETE", f"{comments_url}/{comment_id}")
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Comentario {comment_id} eliminado con éxito.")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo eliminar el comentario {comment_id}. {detalle_http(respuesta)}")

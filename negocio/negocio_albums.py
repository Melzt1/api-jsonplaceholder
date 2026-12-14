from prettytable import PrettyTable

from auxiliares import (
    avisar_cambio_simulado,
    detalle_http,
    respuesta_exitosa,
    solicitar,
)
from auxiliares.urls import albums_url


def get_albums(tabla: PrettyTable):
    respuesta = solicitar("GET", albums_url)
    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["Id", "Id Usuario", "Título"]
        tabla.max_width = {
            "Id": 10,
            "Id Usuario": 10,
            "Título": 30,
        }

        for album in respuesta.json():
            tabla.add_row([album["id"], album["userId"], album["title"]])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió álbumes.")
    else:
        print(f"No se pudieron obtener los álbumes. {detalle_http(respuesta)}")

    return tabla


def get_album_by_id(album_id):
    respuesta = solicitar("GET", f"{albums_url}/{album_id}")
    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió el álbum {album_id}.")
    else:
        print(f"No se pudo obtener el álbum {album_id}. {detalle_http(respuesta)}")

    return None


def post_albums(user_id, title):
    album = {
        "userId": user_id,
        "title": title,
    }
    respuesta = solicitar("POST", albums_url, json=album)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Álbum creado con éxito:")
        if respuesta.content:
            print(f"Info del álbum: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo crear el álbum. {detalle_http(respuesta)}")


def update_album(album_id, user_id, title):
    album = {
        "userId": user_id,
        "title": title,
    }
    respuesta = solicitar("PUT", f"{albums_url}/{album_id}", json=album)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Álbum {album_id} actualizado con éxito:")
        if respuesta.content:
            print(f"Info del álbum: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo actualizar el álbum {album_id}. {detalle_http(respuesta)}")


def delete_album(album_id):
    respuesta = solicitar("DELETE", f"{albums_url}/{album_id}")
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Álbum {album_id} eliminado con éxito.")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo eliminar el álbum {album_id}. {detalle_http(respuesta)}")

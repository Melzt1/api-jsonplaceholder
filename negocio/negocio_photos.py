from prettytable import PrettyTable

from auxiliares import (
    avisar_cambio_simulado,
    detalle_http,
    respuesta_exitosa,
    solicitar,
)
from auxiliares.urls import photos_url


def get_photos(tabla: PrettyTable):
    respuesta = solicitar("GET", photos_url)
    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["Id", "Id Álbum", "Título", "URL", "URL miniatura"]
        tabla.max_width = {
            "Id": 10,
            "Id Álbum": 10,
            "Título": 30,
            "URL": 50,
            "URL miniatura": 50,
        }

        for photo in respuesta.json():
            tabla.add_row([
                photo["id"],
                photo["albumId"],
                photo["title"],
                photo["url"],
                photo["thumbnailUrl"],
            ])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió fotos.")
    else:
        print(f"No se pudieron obtener las fotos. {detalle_http(respuesta)}")

    return tabla


def get_photo_by_id(photo_id):
    respuesta = solicitar("GET", f"{photos_url}/{photo_id}")
    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió la foto {photo_id}.")
    else:
        print(f"No se pudo obtener la foto {photo_id}. {detalle_http(respuesta)}")

    return None


def post_photo(album_id, title, url, thumbnail_url):
    photo = {
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    respuesta = solicitar("POST", photos_url, json=photo)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Foto creada con éxito:")
        if respuesta.content:
            print(f"Info de la foto: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo crear la foto. {detalle_http(respuesta)}")


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    photo = {
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    respuesta = solicitar("PUT", f"{photos_url}/{photo_id}", json=photo)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Foto {photo_id} actualizada con éxito:")
        if respuesta.content:
            print(f"Info de la foto: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo actualizar la foto {photo_id}. {detalle_http(respuesta)}")


def delete_photo(photo_id):
    respuesta = solicitar("DELETE", f"{photos_url}/{photo_id}")
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Foto {photo_id} eliminada con éxito.")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo eliminar la foto {photo_id}. {detalle_http(respuesta)}")

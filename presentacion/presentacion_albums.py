"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares import (
    solicitar_entero_en_rango,
    solicitar_id_usuario,
    solicitar_texto,
)
from negocio import (
    delete_album,
    get_album_by_id,
    get_albums,
    post_albums,
    update_album,
)

ID_ALBUM_MIN = 1
ID_ALBUM_MAX = 100


def _solicitar_id_album():
    return solicitar_entero_en_rango("Ingrese ID del álbum", ID_ALBUM_MIN, ID_ALBUM_MAX)


def obtener_albums():
    tabla_albums = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_albums = get_albums(tabla_albums)

    if len(tabla_albums.rows) > 0:
        print(tabla_albums)


def obtener_album_por_id():
    id_album = _solicitar_id_album()
    album = get_album_by_id(id_album)
    if album is None:
        return

    tabla_album = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_album.field_names = ["Id", "Id Usuario", "Título"]
    tabla_album.add_row([
        album["id"],
        album["userId"],
        album["title"],
    ])
    print(tabla_album)


def crear_album():
    id_usuario = solicitar_id_usuario()
    titulo = solicitar_texto("Título del Álbum: ")

    post_albums(id_usuario, titulo)


def actualizar_album():
    id_album = _solicitar_id_album()
    id_usuario = solicitar_id_usuario()
    titulo = solicitar_texto("Nuevo título del Álbum: ")

    update_album(id_album, id_usuario, titulo)


def eliminar_album():
    id_album = _solicitar_id_album()
    delete_album(id_album)

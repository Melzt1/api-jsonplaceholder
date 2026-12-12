from prettytable import PrettyTable, HRuleStyle

from auxiliares import solicitar_entero
from negocio import (
    get_albums,
    get_albums_by_id,
    post_albums,
    update_albums,
    delete_albums
)

def _solicitar_id_album():
    while True:
        id_album = solicitar_entero('Ingrese ID del álbum [1-100]: ')
        if 1 <= id_album <= 100:
            return id_album
        print('El ID del álbum debe estar entre 1 y 100.')


def _solicitar_id_usuario():
    while True:
        id_usuario = solicitar_entero('Ingrese ID de usuario [1-10]: ')
        if 1 <= id_usuario <= 10:
            return id_usuario
        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_titulo(mensaje):
    while True:
        titulo = input(mensaje).strip()
        if titulo:
            return titulo
        print('El título no puede estar vacío.')


def obtener_albums():
    tabla_albums = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_albums = get_albums(tabla_albums)

    if len(tabla_albums.rows) > 0:
        print(tabla_albums)


def obtener_album_por_id():
    id_album = _solicitar_id_album()
    album = get_albums_by_id(id_album)
    if album is None:
        return

    tabla_album = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_album.field_names = ['Id', 'Id Usuario', 'Título']
    tabla_album.add_row([album['id'], album['userId'], album['title']])
    print(tabla_album)


def crear_album():
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_titulo('Título del Álbum: ')

    post_albums(id_usuario, titulo)


def actualizar_album():
    id_album = _solicitar_id_album()
    id_usuario = _solicitar_id_usuario()
    titulo = _solicitar_titulo('Nuevo título del Álbum: ')

    update_albums(id_album, id_usuario, titulo)


def eliminar_album():
    id_album = _solicitar_id_album()
    delete_albums(id_album)
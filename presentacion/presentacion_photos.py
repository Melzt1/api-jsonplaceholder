from prettytable import PrettyTable, HRuleStyle

from auxiliares import (
    solicitar_entero_en_rango,
    solicitar_texto,
    solicitar_url
)
from negocio import (
    get_photos,
    get_photo_by_id,
    post_photo,
    update_photo,
    delete_photo
)

ID_FOTO_MIN = 1
ID_FOTO_MAX = 5000
ID_ALBUM_MIN = 1
ID_ALBUM_MAX = 100


def _solicitar_id_photo():
    return solicitar_entero_en_rango("Ingrese ID de la foto", ID_FOTO_MIN, ID_FOTO_MAX)


def _solicitar_id_album():
    return solicitar_entero_en_rango("Ingrese ID del album", ID_ALBUM_MIN, ID_ALBUM_MAX)


def obtener_photos():
    tabla_photos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photos = get_photos(tabla_photos)

    if len(tabla_photos.rows) > 0:
        print(tabla_photos)


def obtener_photo_por_id():
    id_photo = _solicitar_id_photo()
    photo = get_photo_by_id(id_photo)
    if photo is None:
        return

    tabla_photo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photo.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL miniatura']
    tabla_photo.add_row([
        photo['id'],
        photo['albumId'],
        photo['title'],
        photo['url'],
        photo['thumbnailUrl']
    ])
    print(tabla_photo)


def crear_photo():
    id_album = _solicitar_id_album()
    titulo = solicitar_texto("Ingrese el Titulo: ")
    url = solicitar_url("Ingrese la URL (ej. https://ejemplo.com): ")  # Se valida el formato
    url_miniatura = solicitar_url("Ingrese la URL de la miniatura: ") # Se valida el formato     
    post_photo(id_album, titulo, url, url_miniatura)


def actualizar_photo():
    id_photo = _solicitar_id_photo()
    id_album = _solicitar_id_album()
    titulo = solicitar_texto("Ingrese el Titulo: ")
    url = solicitar_url("Ingrese la URL (ej. https://ejemplo.com): ")  # Se valida el formato
    url_miniatura = solicitar_url("Ingrese la URL de la miniatura: ") # Se valida el formato     
    update_photo(id_photo, id_album, titulo, url, url_miniatura)


def eliminar_photo():
    id_photo = _solicitar_id_photo()
    delete_photo(id_photo)

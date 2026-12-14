"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import (
    grupos,
    VOLVER_MENU_PRINCIPAL,
    SELECCIONE_GRUPO,
    SELECCIONE_OPERACION,
    OPCION_NO_VALIDA,
    SALIR
)
from presentacion.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)
from presentacion.presentacion_todos import (
    obtener_todos,
    obtener_todo_por_id,
    crear_todo,
    actualizar_todo,
    eliminar_todo
)
from presentacion.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)
from presentacion.presentacion_comments import (
    obtener_comments,
    obtener_comment_por_id,
    crear_comment,
    actualizar_comment,
    eliminar_comment
)
from presentacion.presentacion_photos import (
    obtener_photos,
    obtener_photo_por_id,
    crear_photo,
    actualizar_photo,
    eliminar_photo
)
from presentacion.presentacion_users import (
    obtener_users,
    obtener_user_por_id,
    crear_user,
    actualizar_user,
    eliminar_user
)


ACCIONES_POR_GRUPO = {
    "posts": {
        "1": ("GET (todas)", obtener_posts),
        "2": ("GET por ID", obtener_post_por_id),
        "3": ("POST", crear_post),
        "4": ("PUT", actualizar_post),
        "5": ("DELETE", eliminar_post),
    },
    "albums": {
        "1": ("GET (todos)", obtener_albums),
        "2": ("GET por ID", obtener_album_por_id),
        "3": ("POST", crear_album),
        "4": ("PUT", actualizar_album),
        "5": ("DELETE", eliminar_album),
    },
    "todos": {
        "1": ("GET (todas)", obtener_todos),
        "2": ("GET por ID", obtener_todo_por_id),
        "3": ("POST", crear_todo),
        "4": ("PUT", actualizar_todo),
        "5": ("DELETE", eliminar_todo),
    },
    "comments": {
        "1": ("GET (todos)", obtener_comments),
        "2": ("GET por ID", obtener_comment_por_id),
        "3": ("POST", crear_comment),
        "4": ("PUT", actualizar_comment),
        "5": ("DELETE", eliminar_comment),
    },  
    "photos": {
        "1": ("GET (todas)", obtener_photos),
        "2": ("GET por ID", obtener_photo_por_id),
        "3": ("POST", crear_photo),
        "4": ("PUT", actualizar_photo),
        "5": ("DELETE", eliminar_photo),
    },
    "users": {
        "1": ("GET (todos)", obtener_users),
        "2": ("GET por ID", obtener_user_por_id),
        "3": ("POST", crear_user),
        "4": ("PUT", actualizar_user),
        "5": ("DELETE", eliminar_user),
    }      
}


def menu_recurso(nombre, acciones):
    while True:
        print(f"\n=== Operaciones de {nombre} ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print(VOLVER_MENU_PRINCIPAL)

        seleccion = input(SELECCIONE_OPERACION).strip()

        if seleccion == "0":
            return

        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print(OPCION_NO_VALIDA)


def menu_principal():
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print(SALIR)

        seleccion = input(SELECCIONE_GRUPO).strip()

        if seleccion == "0":
            return

        if seleccion not in grupos:
            print(OPCION_NO_VALIDA)
            continue

        grupo = grupos[seleccion]
        print(f"Grupo seleccionado: {grupo}")

        menu_recurso(grupo, ACCIONES_POR_GRUPO[grupo])
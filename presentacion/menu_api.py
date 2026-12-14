"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import (
    OPCION_NO_VALIDA,
    SALIR,
    SELECCIONE_GRUPO,
    SELECCIONE_OPERACION,
    VOLVER_MENU_PRINCIPAL,
    grupos,
)
from presentacion.presentacion_albums import (
    actualizar_album,
    crear_album,
    eliminar_album,
    obtener_album_por_id,
    obtener_albums,
)
from presentacion.presentacion_comments import (
    actualizar_comment,
    crear_comment,
    eliminar_comment,
    obtener_comment_por_id,
    obtener_comments,
)
from presentacion.presentacion_photos import (
    actualizar_photo,
    crear_photo,
    eliminar_photo,
    obtener_photo_por_id,
    obtener_photos,
)
from presentacion.presentacion_posts import (
    actualizar_post,
    crear_post,
    eliminar_post,
    obtener_post_por_id,
    obtener_posts,
)
from presentacion.presentacion_todos import (
    actualizar_todo,
    crear_todo,
    eliminar_todo,
    obtener_todo_por_id,
    obtener_todos,
)
from presentacion.presentacion_users import (
    actualizar_user,
    crear_user,
    eliminar_user,
    obtener_user_por_id,
    obtener_users,
)

ACCIONES_POR_GRUPO = {
    "posts": {
        "1": ("Consultar todas las publicaciones.", obtener_posts),
        "2": ("Consultar publicación por ID.", obtener_post_por_id),
        "3": ("Crear publicación.", crear_post),
        "4": ("Actualizar publicación.", actualizar_post),
        "5": ("Eliminar publicación.", eliminar_post),
    },
    "albums": {
        "1": ("Consultar todos los álbumes.", obtener_albums),
        "2": ("Consultar álbum por ID.", obtener_album_por_id),
        "3": ("Crear álbum.", crear_album),
        "4": ("Actualizar álbum.", actualizar_album),
        "5": ("Eliminar álbum.", eliminar_album),
    },
    "todos": {
        "1": ("Consultar todas las tareas.", obtener_todos),
        "2": ("Consultar tarea por ID.", obtener_todo_por_id),
        "3": ("Crear tarea.", crear_todo),
        "4": ("Actualizar tarea.", actualizar_todo),
        "5": ("Eliminar tarea.", eliminar_todo),
    },
    "comments": {
        "1": ("Consultar todos los comentarios.", obtener_comments),
        "2": ("Consultar comentario por ID.", obtener_comment_por_id),
        "3": ("Crear comentario.", crear_comment),
        "4": ("Actualizar comentario.", actualizar_comment),
        "5": ("Eliminar comentario.", eliminar_comment),
    },
    "photos": {
        "1": ("Consultar todas las fotos.", obtener_photos),
        "2": ("Consultar foto por ID.", obtener_photo_por_id),
        "3": ("Crear foto.", crear_photo),
        "4": ("Actualizar foto.", actualizar_photo),
        "5": ("Eliminar foto.", eliminar_photo),
    },
    "users": {
        "1": ("Consultar todos los usuarios.", obtener_users),
        "2": ("Consultar usuario por ID.", obtener_user_por_id),
        "3": ("Crear usuario.", crear_user),
        "4": ("Actualizar usuario.", actualizar_user),
        "5": ("Eliminar usuario.", eliminar_user),
    },
}


def menu_recurso(nombre, acciones):
    """Muestra el submenú de un recurso y ejecuta la operación elegida."""
    while True:
        print(f"\n=== Operaciones de {nombre} ===")
        for opcion, (descripcion, _) in acciones.items():
            print(f"{opcion}. {descripcion}")
        print(VOLVER_MENU_PRINCIPAL)

        seleccion = input(SELECCIONE_OPERACION).strip()

        if seleccion == "6":
            return

        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print(OPCION_NO_VALIDA)


def menu_principal():
    """Muestra el menú principal y abre el submenú del grupo elegido."""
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

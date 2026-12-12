"""Menús para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import (
    grupos,
    VOLVER_MENU_PRINCIPAL,
    SELECCIONE_OPCION,
    OPCION_NO_VALIDA
)
from presentacion.presentacion_posts import (
    obtener_posts,
    obtener_post_por_id,
    crear_post,
    actualizar_post,
    eliminar_post
)

from presentacion.presentacion_albums import (
    obtener_albums,
    obtener_album_por_id,
    crear_album,
    actualizar_album,
    eliminar_album
)


def menu_posts():
    """Solicita y ejecuta una operación GET o CRUD para el grupo posts."""
    acciones = {
        "1": ("GET (todas)", obtener_posts),
        "2": ("GET por ID", obtener_post_por_id),
        "3": ("POST", crear_post),
        "4": ("PUT", actualizar_post),
        "5": ("DELETE", eliminar_post),
    }

    while True:
        print("\n=== Operaciones de posts ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print(VOLVER_MENU_PRINCIPAL)

        seleccion = input(SELECCIONE_OPCION).strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print(OPCION_NO_VALIDA)

def menu_albums():
    acciones = {
        "1": ("GET (todas)", obtener_albums),
        "2": ("GET por ID", obtener_album_por_id),
        "3": ("POST", crear_album),
        "4": ("PUT", actualizar_album),
        "5": ("DELETE", eliminar_album),
    }

    while True:
        print("\n=== Operaciones de albums ===")
        for opcion, (metodo, _) in acciones.items():
            print(f"{opcion}. {metodo}")
        print(VOLVER_MENU_PRINCIPAL)

        seleccion = input(SELECCIONE_OPCION).strip()
        if seleccion == "6":
            return
        if seleccion in acciones:
            acciones[seleccion][1]()
        else:
            print(OPCION_NO_VALIDA)            


def menu_principal():
    """Solicita y devuelve un grupo de datos de JSONPlaceholder."""
    while True:
        print("\n=== Menú principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")

        seleccion = input("Seleccione el grupo de datos [1-6]: ").strip()
        if seleccion in grupos:
            grupo = grupos[seleccion]
            print(f"Grupo seleccionado: {grupo}")
            if grupo == "posts":
                menu_posts()
                continue
            elif grupo == "albums":
                menu_albums()
                continue
            else:
                print(
                    f"Las operaciones para '{grupo}' deben ser implementadas "
                    "por los estudiantes."
                )
            return grupo

        print("Opción no válida. Intente nuevamente.")
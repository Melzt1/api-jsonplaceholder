from prettytable import PrettyTable

from auxiliares import (
    avisar_cambio_simulado,
    detalle_http,
    respuesta_exitosa,
    solicitar,
)
from auxiliares.urls import todos_url


def get_todos(tabla: PrettyTable):
    respuesta = solicitar("GET", todos_url)
    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["Id", "Id Usuario", "Título", "Estado"]
        tabla.max_width = {
            "Id": 10,
            "Id Usuario": 10,
            "Título": 30,
            "Estado": 20,
        }

        for todo in respuesta.json():
            tabla.add_row([
                todo["id"],
                todo["userId"],
                todo["title"],
                "Completado" if todo["completed"] else "No completado",
            ])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió tareas.")
    else:
        print(f"No se pudieron obtener las tareas. {detalle_http(respuesta)}")

    return tabla


def get_todo_by_id(todo_id):
    respuesta = solicitar("GET", f"{todos_url}/{todo_id}")
    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió la tarea {todo_id}.")
    else:
        print(f"No se pudo obtener la tarea {todo_id}. {detalle_http(respuesta)}")

    return None


def post_todos(user_id, title, completed):
    todo = {
        "userId": user_id,
        "title": title,
        "completed": completed,
    }
    respuesta = solicitar("POST", todos_url, json=todo)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Tarea creada con éxito:")
        if respuesta.content:
            print(f"Info de la tarea: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo crear la tarea. {detalle_http(respuesta)}")


def update_todo(todo_id, user_id, title, completed):
    todo = {
        "userId": user_id,
        "title": title,
        "completed": completed,
    }
    respuesta = solicitar("PUT", f"{todos_url}/{todo_id}", json=todo)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Tarea {todo_id} actualizada con éxito:")
        if respuesta.content:
            print(f"Info de la tarea: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo actualizar la tarea {todo_id}. {detalle_http(respuesta)}")


def delete_todo(todo_id):
    respuesta = solicitar("DELETE", f"{todos_url}/{todo_id}")
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Tarea {todo_id} eliminada con éxito.")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo eliminar la tarea {todo_id}. {detalle_http(respuesta)}")

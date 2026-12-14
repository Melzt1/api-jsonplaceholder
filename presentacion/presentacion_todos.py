"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares import (
    solicitar_entero_en_rango,
    solicitar_id_usuario,
    solicitar_si_no,
    solicitar_texto,
)
from negocio import (
    delete_todo,
    get_todo_by_id,
    get_todos,
    post_todos,
    update_todo,
)

ID_TODO_MIN = 1
ID_TODO_MAX = 200


def _solicitar_id_todo():
    return solicitar_entero_en_rango("Ingrese ID de la tarea", ID_TODO_MIN, ID_TODO_MAX)


def obtener_todos():
    tabla_todos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todos = get_todos(tabla_todos)

    if len(tabla_todos.rows) > 0:
        print(tabla_todos)


def obtener_todo_por_id():
    id_todo = _solicitar_id_todo()
    todo = get_todo_by_id(id_todo)
    if todo is None:
        return

    tabla_todo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_todo.field_names = ["Id", "Id Usuario", "Título", "Estado"]
    tabla_todo.add_row([
        todo["id"],
        todo["userId"],
        todo["title"],
        "Completado" if todo["completed"] else "No completado",
    ])
    print(tabla_todo)


def crear_todo():
    id_usuario = solicitar_id_usuario()
    titulo = solicitar_texto("Título de la tarea: ")
    completada = solicitar_si_no("¿Tarea completada? (S/N): ")

    post_todos(id_usuario, titulo, completada)


def actualizar_todo():
    id_todo = _solicitar_id_todo()
    id_usuario = solicitar_id_usuario()
    titulo = solicitar_texto("Nuevo título de la tarea: ")
    completada = solicitar_si_no("¿Tarea completada? (S/N): ")

    update_todo(id_todo, id_usuario, titulo, completada)


def eliminar_todo():
    id_todo = _solicitar_id_todo()
    delete_todo(id_todo)

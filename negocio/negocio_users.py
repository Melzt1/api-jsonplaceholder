from prettytable import PrettyTable

from auxiliares import (
    avisar_cambio_simulado,
    detalle_http,
    respuesta_exitosa,
    solicitar,
)
from auxiliares.urls import users_url


def get_users(tabla: PrettyTable):
    respuesta = solicitar("GET", users_url)
    if respuesta is None:
        return tabla

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ["Id","Nombre","Usuario","Correo","Ciudad","Empresa","Teléfono","Sitio web"]
        tabla.max_width = {
            "Id": 10,
            "Nombre": 30,
            "Usuario": 20,
            "Correo": 50,
            "Ciudad": 20,
            "Empresa": 30,
            "Teléfono": 25,
            "Sitio web": 30,
        }

        for user in respuesta.json():
            tabla.add_row([
                user["id"],
                user["name"],
                user["username"],
                user["email"],
                user["address"]["city"],
                user["company"]["name"],
                user["phone"],
                user["website"],
            ])
    elif respuesta_exitosa(respuesta):
        print("La API no devolvió usuarios.")
    else:
        print(f"No se pudieron obtener los usuarios. {detalle_http(respuesta)}")

    return tabla


def get_user_by_id(user_id):
    respuesta = solicitar("GET", f"{users_url}/{user_id}")
    if respuesta is None:
        return None

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if respuesta_exitosa(respuesta):
        print(f"La API no devolvió el usuario {user_id}.")
    else:
        print(f"No se pudo obtener el usuario {user_id}. {detalle_http(respuesta)}")

    return None


def post_users(name, username, email, phone, website, address, company):
    user = {
        "name": name,
        "username": username,
        "email": email,
        "phone": phone,
        "website": website,
        "address": address,
        "company": company,
    }
    respuesta = solicitar("POST", users_url, json=user)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print("Usuario creado con éxito:")
        if respuesta.content:
            print(f"Info del usuario: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo crear el usuario. {detalle_http(respuesta)}")


def update_user(user_id, name, username, email, phone, website, address, company):
    user = {
        "name": name,
        "username": username,
        "email": email,
        "phone": phone,
        "website": website,
        "address": address,
        "company": company,
    }
    respuesta = solicitar("PUT", f"{users_url}/{user_id}", json=user)
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Usuario {user_id} actualizado con éxito:")
        if respuesta.content:
            print(f"Info del usuario: {respuesta.json()}")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo actualizar el usuario {user_id}. {detalle_http(respuesta)}")


def delete_user(user_id):
    respuesta = solicitar("DELETE", f"{users_url}/{user_id}")
    if respuesta is None:
        return

    if respuesta_exitosa(respuesta):
        print(f"Usuario {user_id} eliminado con éxito.")
        avisar_cambio_simulado()
    else:
        print(f"No se pudo eliminar el usuario {user_id}. {detalle_http(respuesta)}")

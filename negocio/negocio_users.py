import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_users(tabla: PrettyTable):
    respuesta = requests.get(users_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Correo', 'Ciudad', 'Empresa', 'Teléfono']
        tabla.max_width = {
            'Id': 10,
            'Nombre': 30,
            'Usuario': 20,
            'Correo': 50,
            'Ciudad': 20,
            'Empresa': 30,
            'Teléfono': 25
        }

        for user in respuesta.json():
            tabla.add_row([
                user['id'],
                user['name'],
                user['username'],
                user['email'],
                user['address']['city'],
                user['company']['name'],
                user['phone']
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_user_by_id(user_id):
    respuesta = requests.get(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}.')

    return None


# address y company llegan como diccionario porque van anidados en el JSON
def post_users(name, username, email, phone, website, address, company):
    user = {
        'name': name,
        'username': username,
        'email': email,
        'phone': phone,
        'website': website,
        'address': address,
        'company': company
    }
    respuesta = requests.post(users_url, json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo crear el usuario.')


# address y company llegan como diccionario porque van anidados en el JSON
def update_user(user_id, name, username, email, phone, website, address, company):
    user = {
        'name': name,
        'username': username,
        'email': email,
        'phone': phone,
        'website': website,
        'address': address,
        'company': company
    }
    respuesta = requests.put(f'{users_url}/{user_id}', json=user)

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print(f'No se pudo actualizar el usuario {user_id}.')


def delete_user(user_id):
    respuesta = requests.delete(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print(f'No se pudo eliminar el usuario {user_id}.')
"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares import (
    solicitar_correo,
    solicitar_entero_en_rango,
    solicitar_texto,
)
from negocio import (
    delete_user,
    get_user_by_id,
    get_users,
    post_users,
    update_user,
)

ID_USER_MIN = 1
ID_USER_MAX = 10


def _solicitar_id_user():
    return solicitar_entero_en_rango("Ingrese ID del usuario", ID_USER_MIN, ID_USER_MAX)


def _solicitar_direccion():
    calle = solicitar_texto("Calle: ")
    numero = solicitar_texto("Número/Suite: ")
    ciudad = solicitar_texto("Ciudad: ")
    codigo_postal = solicitar_texto("Código postal: ")
    latitud = solicitar_texto("Latitud (ej. -37.3159): ")
    longitud = solicitar_texto("Longitud (ej. 81.1496): ")

    return {
        "street": calle,
        "suite": numero,
        "city": ciudad,
        "zipcode": codigo_postal,
        "geo": {
            "lat": latitud,
            "lng": longitud,
        },
    }


def _solicitar_empresa():
    nombre = solicitar_texto("Nombre de la empresa: ")
    lema = solicitar_texto("Lema de la empresa (catchPhrase): ")
    servicios = solicitar_texto("Servicios de la empresa (bs): ")

    return {
        "name": nombre,
        "catchPhrase": lema,
        "bs": servicios,
    }


def _formatear_direccion(direccion):
    """Une los datos de la dirección en un solo texto."""
    partes = [
        direccion["street"],
        direccion["suite"],
        direccion["city"],
        direccion["zipcode"],
    ]
    geo = direccion["geo"]
    partes.append(f"(geo: {geo['lat']}, {geo['lng']})")
    return ", ".join(partes)


def _formatear_empresa(empresa):
    """Une los datos de la empresa en un solo texto."""
    return " | ".join([
        empresa["name"],
        empresa["catchPhrase"],
        empresa["bs"],
    ])


def obtener_users():
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    id_user = _solicitar_id_user()
    user = get_user_by_id(id_user)
    if user is None:
        return

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = ["Id", "Nombre", "Usuario", "Correo", "Teléfono", "Sitio web", "Dirección", "Empresa"]
    tabla_user.max_width = {
        "Nombre": 25,
        "Correo": 30,
        "Sitio web": 25,
        "Dirección": 50,
        "Empresa": 50,
    }
    tabla_user.add_row([
        user["id"],
        user["name"],
        user["username"],
        user["email"],
        user["phone"],
        user["website"],
        _formatear_direccion(user["address"]),
        _formatear_empresa(user["company"]),
    ])
    print(tabla_user)


def crear_user():
    nombre = solicitar_texto("Nombre completo: ")
    usuario = solicitar_texto("Nombre de usuario: ")
    correo = solicitar_correo("Correo: ")
    telefono = solicitar_texto("Teléfono: ")
    sitio = solicitar_texto("Sitio web (ej. hildegard.org): ")
    direccion = _solicitar_direccion()
    empresa = _solicitar_empresa()

    post_users(nombre, usuario, correo, telefono, sitio, direccion, empresa)


def actualizar_user():
    id_user = _solicitar_id_user()
    nombre = solicitar_texto("Nuevo nombre completo: ")
    usuario = solicitar_texto("Nuevo nombre de usuario: ")
    correo = solicitar_correo("Nuevo correo: ")
    telefono = solicitar_texto("Nuevo teléfono: ")
    sitio = solicitar_texto("Nuevo sitio web: ")
    direccion = _solicitar_direccion()
    empresa = _solicitar_empresa()

    update_user(id_user, nombre, usuario, correo, telefono, sitio, direccion, empresa)


def eliminar_user():
    id_user = _solicitar_id_user()
    delete_user(id_user)

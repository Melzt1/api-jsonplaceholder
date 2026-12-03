from datos.decoradores import manejar_errores_bd

from datos.modelos.user import User

@manejar_errores_bd
def listado_users():
    # list() para forzar la consulta dentro del try/except del decorador
    return list(User.select())

@manejar_errores_bd
def obtener_user_id(id_user: int):
    return User.get_by_id(id_user)

@manejar_errores_bd
def obtener_user_correo(correo_user: str):
    return User.get(User.email == correo_user)

@manejar_errores_bd
def guardar_user(user: User):
    user.save()
    return user # devolvemos el objeto con el id generado por save()
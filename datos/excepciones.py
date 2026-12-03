# Clase base para los errores de la capa de datos
class ErrorRepositorio(Exception):
    pass

class RegistroNoEncontrado(ErrorRepositorio):
    pass

class ErrorIntegridad(ErrorRepositorio):
    pass

class ErrorOperativo(ErrorRepositorio):
    pass

class DatosInvalidos(ErrorRepositorio):
    pass
import functools

from peewee import (
    DataError, 
    IntegrityError, 
    OperationalError, 
    PeeweeException,
    DoesNotExist
)
from datos.excepciones import (
    ErrorIntegridad,
    ErrorOperativo,
    ErrorRepositorio,
    RegistroNoEncontrado,
    DatosInvalidos
)

def manejar_errores_bd(func):
    @functools.wraps(func)
    def envoltura(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        
        except DoesNotExist as error:
            raise RegistroNoEncontrado(f"Registro no encontrado en {func.__name__}.") from error
        
        except IntegrityError as error:
            raise ErrorIntegridad(f"Error de clave unica o clave foránea en {func.__name__}") from error
        
        except OperationalError as error:
            raise ErrorOperativo(f"Error operativo en {func.__name__}") from error
        
        except DataError as error:
            raise DatosInvalidos(f"Datos invalidos en {func.__name__}") from error
        
        except PeeweeException as error:
            raise ErrorRepositorio(f"Error inesperado en {func.__name__}") from error

    return envoltura
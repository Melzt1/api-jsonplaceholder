from auxiliares.validaciones import validar_correo, validar_url

def solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")


def solicitar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("El texto no puede estar vacío.")


# Solicitar un entero dentro de [minimo, maximo] y repite hasta que lo sea
def solicitar_entero_en_rango(mensaje, minimo, maximo):
    while True:
        valor = solicitar_entero(f"{mensaje} [{minimo}-{maximo}]: ")
        if minimo <= valor <= maximo:
            return valor
        print(f"El valor debe estar entre {minimo} y {maximo}.")


# Metodo auxiliar para reducir codigo, muchos modulos solicitan el ID user
def solicitar_id_usuario():
    return solicitar_entero_en_rango('Ingrese ID de usuario', 1, 10)


def solicitar_si_no(mensaje):
    afirmativas = {'S', 'SI'}
    negativas = {'N', 'NO'}
    while True:
        respuesta = input(mensaje).strip().upper()
        if respuesta in afirmativas:
            return True
        if respuesta in negativas:
            return False
        print("Respuesta no válida. Ingrese S o N.")


def solicitar_correo(mensaje):
    while True:
        correo = solicitar_texto(mensaje).strip()
        if validar_correo(correo):
            return correo
        print("El correo no tiene un formato válido.")


def solicitar_url(mensaje):
    while True:
        url = solicitar_texto(mensaje).strip()
        if validar_url(url):
            return url
        print("La URL no tiene un formato válido.")
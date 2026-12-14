"""Utilidades para enviar solicitudes y procesar respuestas HTTP."""

import requests

from auxiliares.mensajes import CAMBIO_SIMULADO

TIEMPO_ESPERA = 10
ERROR_CONEXION = ("No se pudo conectar con la API. Verifique su conexión a internet.")


def respuesta_exitosa(respuesta):
    """Indica si el código HTTP pertenece al rango 2xx."""
    return 200 <= respuesta.status_code < 300


def solicitar(metodo, url, **opciones):
    """Envía una solicitud HTTP y devuelve la respuesta o None si falla."""
    try:
        return requests.request(metodo, url, timeout=TIEMPO_ESPERA, **opciones)
    except requests.RequestException:
        print(ERROR_CONEXION)
        return None


def detalle_http(respuesta):
    """Devuelve el código y el motivo HTTP para los mensajes de error."""
    motivo = f" {respuesta.reason}" if respuesta.reason else ""
    return f"(HTTP {respuesta.status_code}{motivo})"


def avisar_cambio_simulado():
    """Recuerda que JSONPlaceholder no guarda los cambios."""
    print(CAMBIO_SIMULADO)

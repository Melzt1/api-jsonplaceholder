"""Utilidades y constantes auxiliares compartidas por la aplicación."""

from auxiliares.mensajes import (
    CAMBIO_SIMULADO,
    OPCION_NO_VALIDA,
    SALIR,
    SELECCIONE_GRUPO,
    SELECCIONE_OPERACION,
    VOLVER_MENU_PRINCIPAL,
)
from auxiliares.menus import grupos
from auxiliares.respuestas import (
    avisar_cambio_simulado,
    detalle_http,
    respuesta_exitosa,
    solicitar,
)
from auxiliares.urls import (
    albums_url,
    comments_url,
    photos_url,
    posts_url,
    todos_url,
    users_url,
)
from auxiliares.utilidades import (
    solicitar_correo,
    solicitar_entero,
    solicitar_entero_en_rango,
    solicitar_id_usuario,
    solicitar_si_no,
    solicitar_texto,
    solicitar_url,
)
from auxiliares.validaciones import validar_correo, validar_url

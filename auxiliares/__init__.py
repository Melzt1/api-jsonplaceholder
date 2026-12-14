"""Utilidades y constantes auxiliares compartidas por la aplicación."""

from auxiliares.urls import(
    posts_url,
    comments_url,
    albums_url,
    photos_url,
    todos_url,
    users_url
)

from auxiliares.menus import(
    grupos
)

from auxiliares.utilidades import(
    solicitar_entero,
    solicitar_texto,
    solicitar_entero_en_rango,
    solicitar_id_usuario,
    solicitar_si_no,
    solicitar_correo,
    solicitar_url
)

from auxiliares.mensajes import(
    SALIR,
    VOLVER_MENU_PRINCIPAL,
    SELECCIONE_GRUPO,
    SELECCIONE_OPERACION,
    OPCION_NO_VALIDA
)

from auxiliares.validaciones import(
    validar_correo
)
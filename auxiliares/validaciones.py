import re

def validar_correo(correo):
    patron_correo = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return bool(re.fullmatch(patron_correo, correo))


def validar_url(url):
    patron_url = r"https?://(?:www\.)?[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)+(?::\d+)?(?:[/?#][^\s]*)?"
    return bool(re.fullmatch(patron_url, url))

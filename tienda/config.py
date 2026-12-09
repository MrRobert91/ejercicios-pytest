import os


def moneda():
    return os.environ.get("TIENDA_MONEDA", "EUR")

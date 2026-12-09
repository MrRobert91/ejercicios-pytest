"""Cupones de descuento de la tienda.

PASO 1 del reto. Aquí implementas dos funciones pequeñas:
    - TODO 1.1  normalizar_codigo
    - TODO 1.2  buscar_descuento

Sus tests los escribes en tests/unit/test_cupones.py.
"""

# Catálogo de cupones: código -> porcentaje de descuento.
# Ya está hecho, no hace falta tocarlo.
CUPONES = {
    "BIENVENIDA10": 10,
    "VERANO20": 20,
    "VIP50": 50,
}

# BONUS: importe mínimo del carrito (en euros) para poder usar un cupón.
# Los cupones que no aparecen aquí no tienen mínimo.
IMPORTE_MINIMO = {
    "VIP50": 100,
}


# --- Errores de cupones (ya hechos) ---------------------------------------

class CuponError(Exception):
    """Error base de todos los errores de cupones."""


class CuponInvalidoError(CuponError):
    """El código no corresponde a ningún cupón del catálogo."""


class CuponYaAplicadoError(CuponError):
    """El carrito ya tiene un cupón aplicado."""


class CuponYaUsadoError(CuponError):
    """El cliente ya usó este cupón en una compra anterior."""


class ImporteMinimoError(CuponError):
    """El carrito no llega al importe mínimo que pide el cupón (BONUS)."""


# --- Funciones que tienes que implementar ---------------------------------

def normalizar_codigo(codigo: str) -> str:
    """Devuelve el código sin espacios a los lados y en MAYÚSCULAS.

    TODO 1.1
    Los clientes escriben los cupones como quieren: " bienvenida10 ",
    "Verano20"... Esta función los deja todos en el mismo formato.

    Ejemplos:
        normalizar_codigo("bienvenida10")  -> "BIENVENIDA10"
        normalizar_codigo("  VIP50  ")     -> "VIP50"
        normalizar_codigo("Verano20\\n")    -> "VERANO20"

    Pista: los strings de Python tienen los métodos .strip() y .upper().
    """
    return codigo.strip().upper()


def buscar_descuento(codigo: str) -> int:
    """Devuelve el porcentaje de descuento de un cupón.

    TODO 1.2
    1. Normaliza el código con normalizar_codigo (así "vip50" también vale).
    2. Si el código NO está en CUPONES, lanza CuponInvalidoError con un
       mensaje que contenga la palabra "no existe".
    3. Si está, devuelve su porcentaje.

    Ejemplos:
        buscar_descuento("BIENVENIDA10") -> 10
        buscar_descuento(" verano20 ")   -> 20
        buscar_descuento("GRATIS100")    -> lanza CuponInvalidoError

    Pista: para lanzar el error ->  raise CuponInvalidoError(f"El cupón {codigo} no existe")
    """
    codigo = normalizar_codigo(codigo)
    if codigo not in CUPONES:
        raise CuponInvalidoError(f"El cupón {codigo} no existe")
    return CUPONES[codigo]


def comprobar_importe_minimo(codigo: str, importe: float) -> None:
    """BONUS B.1: lanza ImporteMinimoError si el importe no llega al mínimo.

    Busca el mínimo del cupón en IMPORTE_MINIMO (si no aparece, el mínimo
    es 0) y, si importe < mínimo, lanza ImporteMinimoError. Si llega, no
    devuelve nada.

    Ejemplos:
        comprobar_importe_minimo("VIP50", 120)        -> no pasa nada
        comprobar_importe_minimo("VIP50", 99.99)      -> ImporteMinimoError
        comprobar_importe_minimo("BIENVENIDA10", 1)   -> no pasa nada

    Pista: IMPORTE_MINIMO.get(codigo_normalizado, 0)
    """
    codigo = normalizar_codigo(codigo)
    minimo = IMPORTE_MINIMO.get(codigo, 0)
    if importe < minimo:
        raise ImporteMinimoError(
            f"El cupón {codigo} requiere un mínimo de {minimo} €")

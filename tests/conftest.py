import pytest

from tienda.carrito import Carrito


@pytest.fixture
def carrito():
    return Carrito()


@pytest.fixture
def carrito_lleno(carrito):
    """Carrito con 2 teclados a 50 € y 1 ratón a 20 € -> subtotal 120 €."""
    carrito.agregar("teclado", 50.0, 2)
    carrito.agregar("ratón", 20.0)
    return carrito


@pytest.fixture
def carrito_con_cupon(carrito_lleno):
    """carrito_lleno (120 €) con el cupón BIENVENIDA10 aplicado (SOLUCIÓN 2.4)."""
    carrito_lleno.aplicar_cupon("BIENVENIDA10")
    return carrito_lleno

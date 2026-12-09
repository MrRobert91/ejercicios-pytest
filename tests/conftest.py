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
    """TODO 2.4: carrito_lleno (120 €) con el cupón BIENVENIDA10 aplicado.

    Fíjate en carrito_lleno, justo encima: recibe otra fixture, la
    modifica y la devuelve. Haz lo mismo:
      1. Aplica el cupón "BIENVENIDA10" a carrito_lleno.
      2. Devuelve carrito_lleno.
    Y borra la línea pytest.skip(...).

    Mientras no la implementes, los tests que la usan aparecen como
    skipped (s) al ejecutar pytest.
    """
    pytest.skip("TODO 2.4: implementa la fixture carrito_con_cupon en tests/conftest.py")

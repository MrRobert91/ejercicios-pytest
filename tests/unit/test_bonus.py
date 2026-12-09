"""BONUS · Importe mínimo de los cupones (SOLUCIÓN)."""
import pytest

from tienda.cupones import ImporteMinimoError, comprobar_importe_minimo


# SOLUCIÓN B.3a
@pytest.mark.parametrize(
    "codigo, importe",
    [
        ("VIP50", 100),
        ("VIP50", 250),
        ("BIENVENIDA10", 1),
    ],
)
def test_importe_suficiente(codigo, importe):
    comprobar_importe_minimo(codigo, importe)


# SOLUCIÓN B.3b
def test_importe_insuficiente_lanza_error():
    with pytest.raises(ImporteMinimoError):
        comprobar_importe_minimo("VIP50", 99.99)


# SOLUCIÓN B.3c
def test_carrito_pequeno_no_puede_usar_vip50(carrito):
    carrito.agregar("cable", 20.0)
    with pytest.raises(ImporteMinimoError):
        carrito.aplicar_cupon("VIP50")
    assert carrito.cupon is None

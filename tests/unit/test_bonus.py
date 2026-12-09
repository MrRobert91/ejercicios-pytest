"""BONUS · Solo si has terminado los pasos 1 a 5.

B.1  Implementa comprobar_importe_minimo en tienda/cupones.py.
B.2  Llámala desde Carrito.aplicar_cupon (ver su docstring).
B.3  Escribe los tests de abajo.
B.4  Implementa contar_usos en tienda/repositorio_cupones.py y escribe su
     test de integración en tests/integration/test_repositorio_cupones.py
     (recuerda: usa la fixture repo_cupones).
"""
import pytest

from tienda.cupones import ImporteMinimoError, comprobar_importe_minimo  # noqa: F401


# TODO B.3a ─ Parametriza los casos que NO lanzan error:
#     ("VIP50", 100)          justo el mínimo
#     ("VIP50", 250)          por encima
#     ("BIENVENIDA10", 1)     cupón sin mínimo
# El test solo tiene que llamar a la función: si no lanza nada, pasa.
@pytest.mark.parametrize(
    "codigo, importe",
    [
        # TODO B.3a
    ],
)
def test_importe_suficiente(codigo, importe):
    pytest.skip("TODO B.3a")


# TODO B.3b ─ VIP50 con 99.99 € lanza ImporteMinimoError.
def test_importe_insuficiente_lanza_error():
    pytest.skip("TODO B.3b")


# TODO B.3c ─ Un carrito de 20 € no puede usar VIP50, y se queda sin cupón.
# Usa la fixture `carrito`, agrega un producto de 20 € e intenta aplicar
# "VIP50": pytest.raises(ImporteMinimoError) y después carrito.cupon is None.
def test_carrito_pequeno_no_puede_usar_vip50(carrito):
    pytest.skip("TODO B.3c")

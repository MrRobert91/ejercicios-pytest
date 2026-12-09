"""PASO 2 · Tests unitarios del carrito con cupones.

Antes de empezar, implementa TODO 2.1, 2.2 y 2.3 en tienda/carrito.py
(o hazlo a la vez que escribes los tests, uno a uno).

Fixtures disponibles (en tests/conftest.py):
    carrito            -> carrito vacío
    carrito_lleno      -> 2 teclados a 50 € + 1 ratón a 20 € = 120 €
    carrito_con_cupon  -> TODO 2.4: carrito_lleno con BIENVENIDA10

Ejecuta solo este fichero con:
    pytest tests/unit/test_carrito_cupones.py -v
"""
import pytest

from tienda.cupones import CuponInvalidoError, CuponYaAplicadoError  # noqa: F401


# TODO 2.5 ─ aplicar_cupon guarda el código normalizado.
# Aplica " bienvenida10 " a carrito_lleno y comprueba que
# carrito_lleno.cupon == "BIENVENIDA10".
def test_aplicar_cupon_guarda_codigo_normalizado(carrito_lleno):
    pytest.skip("TODO 2.5")


# TODO 2.6 ─ El total aplica el descuento del cupón (parametrizado).
# Con carrito_lleno (120 €) los totales esperados son:
#     BIENVENIDA10 -> 108.0
#     VERANO20     -> 96.0
#     VIP50        -> 60.0
# Rellena la lista y escribe el test: aplica el cupón y comprueba el total.
@pytest.mark.parametrize(
    "codigo, total_esperado",
    [
        # TODO 2.6: añade aquí los tres casos
    ],
)
def test_total_con_cada_cupon(carrito_lleno, codigo, total_esperado):
    pytest.skip("TODO 2.6")


# TODO 2.7 ─ Un cupón inválido lanza error y el carrito se queda SIN cupón.
# Dos comprobaciones:
#   1. pytest.raises(CuponInvalidoError) al aplicar "GRATIS".
#   2. Después, carrito_lleno.cupon is None.
def test_cupon_invalido_no_se_guarda(carrito_lleno):
    pytest.skip("TODO 2.7")


# TODO 2.8 ─ Solo se permite un cupón por carrito.
# Aplica "BIENVENIDA10" y luego intenta aplicar "VERANO20":
# debe lanzar CuponYaAplicadoError.
def test_no_se_pueden_aplicar_dos_cupones(carrito_lleno):
    pytest.skip("TODO 2.8")


# TODO 2.9 ─ quitar_cupon devuelve el carrito a su precio original.
# Usa la fixture carrito_con_cupon (TODO 2.4). Llama a quitar_cupon()
# y comprueba que cupon es None y que el total vuelve a ser 120.0.
def test_quitar_cupon_restaura_el_total(carrito_con_cupon):
    pytest.skip("TODO 2.9")


# TODO 2.10 ─ Un descuento explícito manda sobre el cupón.
# Con carrito_con_cupon (BIENVENIDA10), total(descuento=50) debe ser 60.0
# y total() sin argumentos debe seguir siendo 108.0.
def test_descuento_explicito_manda_sobre_el_cupon(carrito_con_cupon):
    pytest.skip("TODO 2.10")

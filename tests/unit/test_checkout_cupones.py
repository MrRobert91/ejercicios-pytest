"""PASO 4 (parte A) · Tests unitarios de finalizar_compra_con_cupon con Mock.

Antes de empezar, implementa TODO 4.1 en tienda/checkout.py.

Aquí NO usamos ni pasarela real ni base de datos: usamos Mock, igual que
en tests/unit/test_checkout.py (ábrelo, te servirá de ejemplo).

Las fixtures de abajo ya están hechas: te dan una pasarela, un repo de
pedidos y un repo de cupones falsos y configurados.

Recuerda los métodos de Mock que vimos:
    mock.metodo.return_value = valor     -> qué devuelve
    mock.metodo.assert_called_once_with(a, b)
    mock.metodo.assert_not_called()

Ejecuta solo este fichero con:
    pytest tests/unit/test_checkout_cupones.py -v
"""
from unittest.mock import Mock

import pytest

from tienda.checkout import finalizar_compra_con_cupon  # noqa: F401
from tienda.cupones import CuponYaUsadoError  # noqa: F401


@pytest.fixture
def pasarela():
    pasarela = Mock()
    pasarela.cobrar.return_value = "PAY-123"
    return pasarela


@pytest.fixture
def repo_pedidos():
    repo = Mock()
    repo.guardar.return_value = 1
    return repo


@pytest.fixture
def repo_cupones():
    repo = Mock()
    repo.esta_usado.return_value = False  # por defecto, cupón sin usar
    return repo


# TODO 4.2 ─ Compra con cupón: se cobra el total con descuento.
# Con carrito_con_cupon (120 € con BIENVENIDA10) llama a
# finalizar_compra_con_cupon(carrito_con_cupon, pasarela, repo_pedidos,
#                            repo_cupones, "4242", "ana@mail.com")
# y comprueba:
#   - que devuelve 1 (el id del pedido)
#   - pasarela.cobrar.assert_called_once_with(108.0, "4242")
def test_compra_con_cupon_cobra_el_total_con_descuento(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones):
    pytest.skip("TODO 4.2")


# TODO 4.3 ─ Tras la compra, el cupón queda marcado como usado.
# Igual que el anterior, pero comprueba:
#   repo_cupones.marcar_usado.assert_called_once_with("BIENVENIDA10", "ana@mail.com")
def test_compra_con_cupon_marca_el_cupon_como_usado(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones):
    pytest.skip("TODO 4.3")


# TODO 4.4 ─ Si el cliente ya usó el cupón: error y NO se cobra.
#   1. Configura repo_cupones.esta_usado.return_value = True
#   2. pytest.raises(CuponYaUsadoError) al llamar a la función
#   3. pasarela.cobrar.assert_not_called()
#   4. repo_pedidos.guardar.assert_not_called()
def test_cupon_ya_usado_no_cobra(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones):
    pytest.skip("TODO 4.4")


# TODO 4.5 ─ Sin cupón, la compra funciona y no se marca nada.
# Usa carrito_lleno (sin cupón) y comprueba que se cobra 120.0 y que
# repo_cupones.marcar_usado.assert_not_called().
def test_compra_sin_cupon_no_marca_nada(
        carrito_lleno, pasarela, repo_pedidos, repo_cupones):
    pytest.skip("TODO 4.5")


# TODO 4.6 ─ Si la pasarela falla, el cupón NO se gasta.
#   1. pasarela.cobrar.side_effect = TimeoutError("Pasarela caída")
#   2. pytest.raises(TimeoutError) al llamar a la función
#   3. repo_cupones.marcar_usado.assert_not_called()
# Ejemplo: test_pasarela_caida_no_guarda_pedido en tests/unit/test_checkout.py
def test_pasarela_caida_no_gasta_el_cupon(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones):
    pytest.skip("TODO 4.6")

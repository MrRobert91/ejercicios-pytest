"""PASO 4 (parte A) · Tests unitarios de finalizar_compra_con_cupon con Mock (SOLUCIÓN)."""
from unittest.mock import Mock

import pytest

from tienda.checkout import finalizar_compra_con_cupon
from tienda.cupones import CuponYaUsadoError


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


# SOLUCIÓN 4.2
def test_compra_con_cupon_cobra_el_total_con_descuento(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones):
    id_pedido = finalizar_compra_con_cupon(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones,
        "4242", "ana@mail.com")

    assert id_pedido == 1
    pasarela.cobrar.assert_called_once_with(108.0, "4242")


# SOLUCIÓN 4.3
def test_compra_con_cupon_marca_el_cupon_como_usado(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones):
    finalizar_compra_con_cupon(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones,
        "4242", "ana@mail.com")

    repo_cupones.marcar_usado.assert_called_once_with("BIENVENIDA10", "ana@mail.com")


# SOLUCIÓN 4.4
def test_cupon_ya_usado_no_cobra(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones):
    repo_cupones.esta_usado.return_value = True

    with pytest.raises(CuponYaUsadoError):
        finalizar_compra_con_cupon(
            carrito_con_cupon, pasarela, repo_pedidos, repo_cupones,
            "4242", "ana@mail.com")

    pasarela.cobrar.assert_not_called()
    repo_pedidos.guardar.assert_not_called()


# SOLUCIÓN 4.5
def test_compra_sin_cupon_no_marca_nada(
        carrito_lleno, pasarela, repo_pedidos, repo_cupones):
    finalizar_compra_con_cupon(
        carrito_lleno, pasarela, repo_pedidos, repo_cupones,
        "4242", "ana@mail.com")

    pasarela.cobrar.assert_called_once_with(120.0, "4242")
    repo_cupones.marcar_usado.assert_not_called()


# SOLUCIÓN 4.6
def test_pasarela_caida_no_gasta_el_cupon(
        carrito_con_cupon, pasarela, repo_pedidos, repo_cupones):
    pasarela.cobrar.side_effect = TimeoutError("Pasarela caída")

    with pytest.raises(TimeoutError):
        finalizar_compra_con_cupon(
            carrito_con_cupon, pasarela, repo_pedidos, repo_cupones,
            "4242", "ana@mail.com")

    repo_cupones.marcar_usado.assert_not_called()

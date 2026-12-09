from unittest.mock import Mock

import pytest

from tienda.checkout import finalizar_compra


def test_finalizar_compra_cobra_el_total(carrito_lleno):
    pasarela = Mock()
    pasarela.cobrar.return_value = "PAY-123"
    repo = Mock()
    repo.guardar.return_value = 1

    id_pedido = finalizar_compra(carrito_lleno, pasarela, repo, "4242")

    assert id_pedido == 1
    pasarela.cobrar.assert_called_once_with(120.0, "4242")
    repo.guardar.assert_called_once_with(120.0, "PAY-123")


def test_carrito_vacio_no_cobra(carrito):
    pasarela = Mock()
    with pytest.raises(ValueError, match="vacío"):
        finalizar_compra(carrito, pasarela, Mock(), "4242")
    pasarela.cobrar.assert_not_called()


def test_pasarela_caida_no_guarda_pedido(carrito_lleno):
    pasarela = Mock()
    pasarela.cobrar.side_effect = TimeoutError("Pasarela caída")
    repo = Mock()
    with pytest.raises(TimeoutError):
        finalizar_compra(carrito_lleno, pasarela, repo, "4242")
    repo.guardar.assert_not_called()

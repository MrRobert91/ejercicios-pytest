"""Tests de ACEPTACIÓN del reto. NO los modifiques.

Comprueban tu implementación de tienda/ de forma independiente a tus tests.
No se ejecutan con `pytest` a secas. Lánzalos al terminar con:

    pytest -m aceptacion -v

Si todos pasan, tu código cumple el enunciado (los bonus no se evalúan aquí).
"""
import sqlite3
from unittest.mock import Mock

import pytest

from tienda.carrito import Carrito
from tienda.checkout import finalizar_compra_con_cupon
from tienda.cupones import (
    CuponInvalidoError,
    CuponYaAplicadoError,
    CuponYaUsadoError,
    buscar_descuento,
    normalizar_codigo,
)
from tienda.repositorio import RepositorioPedidos
from tienda.repositorio_cupones import RepositorioCupones

pytestmark = pytest.mark.aceptacion


def _carrito_120():
    carrito = Carrito()
    carrito.agregar("teclado", 50.0, 2)
    carrito.agregar("ratón", 20.0)
    return carrito


class _Pasarela:
    def cobrar(self, importe, tarjeta):
        return f"OK-{importe}"


# --- Paso 1 -----------------------------------------------------------------

@pytest.mark.parametrize("entrada, esperado", [
    ("bienvenida10", "BIENVENIDA10"),
    ("  VIP50  ", "VIP50"),
    ("Verano20\n", "VERANO20"),
])
def test_paso1_normalizar_codigo(entrada, esperado):
    assert normalizar_codigo(entrada) == esperado


@pytest.mark.parametrize("codigo, esperado", [
    ("BIENVENIDA10", 10), ("verano20", 20), (" VIP50 ", 50),
])
def test_paso1_buscar_descuento(codigo, esperado):
    assert buscar_descuento(codigo) == esperado


@pytest.mark.parametrize("codigo", ["", "GRATIS", "BIENVENIDA100"])
def test_paso1_cupon_invalido(codigo):
    with pytest.raises(CuponInvalidoError, match="no existe"):
        buscar_descuento(codigo)


# --- Paso 2 -----------------------------------------------------------------

@pytest.mark.parametrize("codigo, total", [
    ("BIENVENIDA10", 108.0), ("verano20", 96.0), ("VIP50", 60.0),
])
def test_paso2_total_con_cupon(codigo, total):
    carrito = _carrito_120()
    carrito.aplicar_cupon(codigo)
    assert carrito.cupon == normalizar_codigo(codigo)
    assert carrito.total() == total


def test_paso2_sin_cupon_y_descuento_explicito():
    carrito = _carrito_120()
    assert carrito.total() == 120.0
    carrito.aplicar_cupon("BIENVENIDA10")
    assert carrito.total(descuento=50) == 60.0


def test_paso2_cupon_invalido_no_se_guarda():
    carrito = _carrito_120()
    with pytest.raises(CuponInvalidoError):
        carrito.aplicar_cupon("GRATIS")
    assert carrito.cupon is None


def test_paso2_un_solo_cupon_y_quitar():
    carrito = _carrito_120()
    carrito.aplicar_cupon("BIENVENIDA10")
    with pytest.raises(CuponYaAplicadoError):
        carrito.aplicar_cupon("VERANO20")
    carrito.quitar_cupon()
    assert carrito.cupon is None
    assert carrito.total() == 120.0


# --- Paso 3 -----------------------------------------------------------------

def test_paso3_repositorio_cupones(tmp_path):
    ruta = tmp_path / "cupones.db"
    repo = RepositorioCupones(ruta)
    assert repo.esta_usado("BIENVENIDA10", "ana@mail.com") is False
    repo.marcar_usado("BIENVENIDA10", "ana@mail.com")
    assert repo.esta_usado("BIENVENIDA10", "ana@mail.com") is True
    assert repo.esta_usado("BIENVENIDA10", "luis@mail.com") is False
    assert repo.esta_usado("VERANO20", "ana@mail.com") is False
    with pytest.raises(sqlite3.IntegrityError):
        repo.marcar_usado("BIENVENIDA10", "ana@mail.com")
    repo.cerrar()

    otra = RepositorioCupones(ruta)
    assert otra.esta_usado("BIENVENIDA10", "ana@mail.com") is True
    otra.cerrar()


# --- Paso 4 -----------------------------------------------------------------

def test_paso4_con_mocks():
    carrito = _carrito_120()
    carrito.aplicar_cupon("BIENVENIDA10")
    pasarela = Mock()
    pasarela.cobrar.return_value = "PAY-1"
    repo_pedidos = Mock()
    repo_pedidos.guardar.return_value = 7
    repo_cupones = Mock()
    repo_cupones.esta_usado.return_value = False

    id_pedido = finalizar_compra_con_cupon(
        carrito, pasarela, repo_pedidos, repo_cupones, "4242", "ana@mail.com")

    assert id_pedido == 7
    pasarela.cobrar.assert_called_once_with(108.0, "4242")
    repo_cupones.marcar_usado.assert_called_once_with("BIENVENIDA10", "ana@mail.com")


def test_paso4_cupon_usado_no_cobra():
    carrito = _carrito_120()
    carrito.aplicar_cupon("BIENVENIDA10")
    pasarela = Mock()
    repo_cupones = Mock()
    repo_cupones.esta_usado.return_value = True

    with pytest.raises(CuponYaUsadoError):
        finalizar_compra_con_cupon(
            carrito, pasarela, Mock(), repo_cupones, "4242", "ana@mail.com")
    pasarela.cobrar.assert_not_called()


def test_paso4_pasarela_caida_no_gasta_cupon():
    carrito = _carrito_120()
    carrito.aplicar_cupon("BIENVENIDA10")
    pasarela = Mock()
    pasarela.cobrar.side_effect = TimeoutError("caída")
    repo_cupones = Mock()
    repo_cupones.esta_usado.return_value = False

    with pytest.raises(TimeoutError):
        finalizar_compra_con_cupon(
            carrito, pasarela, Mock(), repo_cupones, "4242", "ana@mail.com")
    repo_cupones.marcar_usado.assert_not_called()


def test_paso4_sin_cupon_no_marca():
    repo_cupones = Mock()
    pasarela = Mock()
    pasarela.cobrar.return_value = "PAY-2"
    finalizar_compra_con_cupon(
        _carrito_120(), pasarela, Mock(), repo_cupones, "4242", "ana@mail.com")
    pasarela.cobrar.assert_called_once_with(120.0, "4242")
    repo_cupones.marcar_usado.assert_not_called()


def test_paso4_flujo_completo(tmp_path):
    pedidos = RepositorioPedidos(tmp_path / "pedidos.db")
    cupones = RepositorioCupones(tmp_path / "cupones.db")

    primero = _carrito_120()
    primero.aplicar_cupon("BIENVENIDA10")
    id_pedido = finalizar_compra_con_cupon(
        primero, _Pasarela(), pedidos, cupones, "4242", "ana@mail.com")
    assert pedidos.obtener(id_pedido) == (108.0, "OK-108.0")

    segundo = _carrito_120()
    segundo.aplicar_cupon("bienvenida10")
    with pytest.raises(CuponYaUsadoError):
        finalizar_compra_con_cupon(
            segundo, _Pasarela(), pedidos, cupones, "4242", "ana@mail.com")

    otro_id = finalizar_compra_con_cupon(
        segundo, _Pasarela(), pedidos, cupones, "4242", "luis@mail.com")
    assert otro_id != id_pedido

    pedidos.cerrar()
    cupones.cerrar()

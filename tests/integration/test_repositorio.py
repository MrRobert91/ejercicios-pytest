import pytest

from tienda.checkout import finalizar_compra
from tienda.repositorio import RepositorioPedidos

pytestmark = pytest.mark.integracion


class PasarelaFalsa:
    def cobrar(self, importe, tarjeta):
        return f"FAKE-{importe}"


def test_guardar_y_recuperar_pedido(repo):
    id_pedido = repo.guardar(120.0, "PAY-123")
    assert repo.obtener(id_pedido) == (120.0, "PAY-123")


def test_pedido_inexistente_devuelve_none(repo):
    assert repo.obtener(999) is None


def test_datos_persisten_tras_reconectar(tmp_path):
    ruta = tmp_path / "pedidos.db"
    primero = RepositorioPedidos(ruta)
    id_pedido = primero.guardar(50.0, "PAY-1")
    primero.cerrar()

    segundo = RepositorioPedidos(ruta)
    assert segundo.obtener(id_pedido) == (50.0, "PAY-1")
    segundo.cerrar()


def test_compra_completa_queda_en_bd(carrito_lleno, repo):
    id_pedido = finalizar_compra(carrito_lleno, PasarelaFalsa(), repo, "4242")
    assert repo.obtener(id_pedido) == (120.0, "FAKE-120.0")

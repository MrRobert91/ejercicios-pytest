"""PASO 4 (parte B) · El flujo completo con piezas reales (SOLUCIÓN)."""
import pytest

from tienda.carrito import Carrito
from tienda.checkout import finalizar_compra_con_cupon
from tienda.cupones import CuponYaUsadoError

pytestmark = pytest.mark.integracion


class PasarelaFalsa:
    """Un fake: siempre aprueba el pago."""

    def cobrar(self, importe, tarjeta):
        return f"FAKE-{importe}"


def _carrito_nuevo_con_cupon():
    carrito = Carrito()
    carrito.agregar("monitor", 200.0)
    carrito.aplicar_cupon("BIENVENIDA10")
    return carrito


# SOLUCIÓN 4.7
def test_compra_con_cupon_queda_registrada(carrito_con_cupon, repo, repo_cupones):
    id_pedido = finalizar_compra_con_cupon(
        carrito_con_cupon, PasarelaFalsa(), repo, repo_cupones,
        "4242", "ana@mail.com")

    assert repo.obtener(id_pedido) == (108.0, "FAKE-108.0")
    assert repo_cupones.esta_usado("BIENVENIDA10", "ana@mail.com") is True


# SOLUCIÓN 4.8
def test_mismo_cliente_no_repite_cupon(carrito_con_cupon, repo, repo_cupones):
    finalizar_compra_con_cupon(
        carrito_con_cupon, PasarelaFalsa(), repo, repo_cupones,
        "4242", "ana@mail.com")

    with pytest.raises(CuponYaUsadoError):
        finalizar_compra_con_cupon(
            _carrito_nuevo_con_cupon(), PasarelaFalsa(), repo, repo_cupones,
            "4242", "ana@mail.com")


# SOLUCIÓN 4.9
def test_otro_cliente_puede_usar_el_cupon(carrito_con_cupon, repo, repo_cupones):
    primero = finalizar_compra_con_cupon(
        carrito_con_cupon, PasarelaFalsa(), repo, repo_cupones,
        "4242", "ana@mail.com")

    segundo = finalizar_compra_con_cupon(
        _carrito_nuevo_con_cupon(), PasarelaFalsa(), repo, repo_cupones,
        "4242", "luis@mail.com")

    assert segundo != primero
    assert repo.obtener(segundo) == (180.0, "FAKE-180.0")

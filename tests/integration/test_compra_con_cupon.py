"""PASO 4 (parte B) · El flujo completo con piezas reales.

Carrito real + RepositorioPedidos real + RepositorioCupones real (SQLite).
Lo único falso es la pasarela de pago: nunca cobramos de verdad.

Fixtures disponibles: carrito_con_cupon, repo, repo_cupones.

Ejecuta con:
    pytest -m integracion -v
"""
import pytest

from tienda.carrito import Carrito  # noqa: F401
from tienda.checkout import finalizar_compra_con_cupon  # noqa: F401
from tienda.cupones import CuponYaUsadoError  # noqa: F401

pytestmark = pytest.mark.integracion


class PasarelaFalsa:
    """Un fake: siempre aprueba el pago. Ya está hecha."""

    def cobrar(self, importe, tarjeta):
        return f"FAKE-{importe}"


# TODO 4.7 ─ Una compra con cupón queda guardada en las DOS bases de datos.
#   1. id_pedido = finalizar_compra_con_cupon(carrito_con_cupon, PasarelaFalsa(),
#                                             repo, repo_cupones, "4242", "ana@mail.com")
#   2. repo.obtener(id_pedido) debe ser (108.0, "FAKE-108.0")
#   3. repo_cupones.esta_usado("BIENVENIDA10", "ana@mail.com") debe ser True
def test_compra_con_cupon_queda_registrada(carrito_con_cupon, repo, repo_cupones):
    pytest.skip("TODO 4.7")


# TODO 4.8 ─ El mismo cliente no puede usar el cupón dos veces.
#   1. Haz una primera compra con carrito_con_cupon y "ana@mail.com".
#   2. Crea un carrito NUEVO: Carrito(), agrégale un producto y aplícale
#      "BIENVENIDA10".
#   3. La segunda compra con "ana@mail.com" debe lanzar CuponYaUsadoError.
def test_mismo_cliente_no_repite_cupon(carrito_con_cupon, repo, repo_cupones):
    pytest.skip("TODO 4.8")


# TODO 4.9 ─ Otro cliente SÍ puede usar el mismo cupón.
# Como el anterior, pero la segunda compra es con "luis@mail.com" y debe
# funcionar (devuelve un id de pedido distinto del primero).
def test_otro_cliente_puede_usar_el_cupon(carrito_con_cupon, repo, repo_cupones):
    pytest.skip("TODO 4.9")

"""PASO 2 · Tests unitarios del carrito con cupones (SOLUCIÓN)."""
import pytest

from tienda.cupones import CuponInvalidoError, CuponYaAplicadoError


# SOLUCIÓN 2.5
def test_aplicar_cupon_guarda_codigo_normalizado(carrito_lleno):
    carrito_lleno.aplicar_cupon(" bienvenida10 ")
    assert carrito_lleno.cupon == "BIENVENIDA10"


# SOLUCIÓN 2.6
@pytest.mark.parametrize(
    "codigo, total_esperado",
    [
        ("BIENVENIDA10", 108.0),
        ("VERANO20", 96.0),
        ("VIP50", 60.0),
    ],
)
def test_total_con_cada_cupon(carrito_lleno, codigo, total_esperado):
    carrito_lleno.aplicar_cupon(codigo)
    assert carrito_lleno.total() == total_esperado


# SOLUCIÓN 2.7
def test_cupon_invalido_no_se_guarda(carrito_lleno):
    with pytest.raises(CuponInvalidoError):
        carrito_lleno.aplicar_cupon("GRATIS")
    assert carrito_lleno.cupon is None


# SOLUCIÓN 2.8
def test_no_se_pueden_aplicar_dos_cupones(carrito_lleno):
    carrito_lleno.aplicar_cupon("BIENVENIDA10")
    with pytest.raises(CuponYaAplicadoError):
        carrito_lleno.aplicar_cupon("VERANO20")


# SOLUCIÓN 2.9
def test_quitar_cupon_restaura_el_total(carrito_con_cupon):
    carrito_con_cupon.quitar_cupon()
    assert carrito_con_cupon.cupon is None
    assert carrito_con_cupon.total() == 120.0


# SOLUCIÓN 2.10
def test_descuento_explicito_manda_sobre_el_cupon(carrito_con_cupon):
    assert carrito_con_cupon.total(descuento=50) == 60.0
    assert carrito_con_cupon.total() == 108.0

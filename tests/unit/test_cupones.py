"""PASO 1 · Tests unitarios de tienda/cupones.py (SOLUCIÓN)."""
import pytest

from tienda.cupones import CuponInvalidoError, buscar_descuento, normalizar_codigo


# SOLUCIÓN 1.3
def test_normalizar_pasa_a_mayusculas():
    assert normalizar_codigo("bienvenida10") == "BIENVENIDA10"


# SOLUCIÓN 1.4
@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("bienvenida10", "BIENVENIDA10"),
        ("  VIP50  ", "VIP50"),
        ("Verano20", "VERANO20"),
        (" bienvenida10\n", "BIENVENIDA10"),
    ],
)
def test_normalizar_codigo(entrada, esperado):
    assert normalizar_codigo(entrada) == esperado


# SOLUCIÓN 1.5
@pytest.mark.parametrize(
    "codigo, esperado",
    [
        ("BIENVENIDA10", 10),
        ("VERANO20", 20),
        ("VIP50", 50),
    ],
)
def test_buscar_descuento_cupones_validos(codigo, esperado):
    assert buscar_descuento(codigo) == esperado


# SOLUCIÓN 1.6
def test_buscar_descuento_normaliza_el_codigo():
    assert buscar_descuento("  vip50 ") == 50


# SOLUCIÓN 1.7
def test_cupon_inexistente_lanza_error():
    with pytest.raises(CuponInvalidoError, match="no existe"):
        buscar_descuento("GRATIS")


# SOLUCIÓN 1.8
@pytest.mark.parametrize(
    "codigo",
    ["", "BIENVENIDA", "BIENVENIDA100", "GRATIS"],
)
def test_codigos_invalidos(codigo):
    with pytest.raises(CuponInvalidoError):
        buscar_descuento(codigo)

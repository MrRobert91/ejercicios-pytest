import pytest

from tienda.precios import aplicar_descuento


def test_descuento_del_20_por_ciento():
    assert aplicar_descuento(1000, 20) == 800


def test_porcentaje_fuera_de_rango_lanza_error():
    with pytest.raises(ValueError, match="entre 0 y 100"):
        aplicar_descuento(100, 150)


@pytest.mark.parametrize(
    "precio, porcentaje, esperado",
    [
        (100, 0, 100),
        (100, 100, 0),
        (80, 25, 60),
        (19.99, 10, 17.99),
    ],
    ids=["sin-descuento", "gratis", "cuarto", "decimales"],
)
def test_aplicar_descuento(precio, porcentaje, esperado):
    assert aplicar_descuento(precio, porcentaje) == esperado

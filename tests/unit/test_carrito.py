import pytest


def test_carrito_nuevo_esta_vacio(carrito):
    assert carrito.total() == 0


def test_total_suma_todas_las_lineas(carrito_lleno):
    assert carrito_lleno.total() == 120.0


def test_total_con_descuento(carrito_lleno):
    assert carrito_lleno.total(descuento=50) == 60.0


def test_cantidad_negativa_lanza_error(carrito):
    with pytest.raises(ValueError, match="positiva"):
        carrito.agregar("cable", 5.0, cantidad=-1)


# SOLUCIÓN 2.11: el test que quedó pendiente en la masterclass, ya sin skip.
def test_aplicar_cupon(carrito_lleno):
    carrito_lleno.aplicar_cupon("BIENVENIDA10")
    assert carrito_lleno.total() == 108.0

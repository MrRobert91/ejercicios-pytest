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


# TODO 2.11 (último del paso 2): este es el test que dejamos pendiente en la
# masterclass. Cuando aplicar_cupon funcione:
#   1. Borra el decorador @pytest.mark.skip.
#   2. Sustituye el `...` por: aplica "BIENVENIDA10" a carrito_lleno y
#      comprueba que el total es 108.0.
@pytest.mark.skip(reason="Pendiente: cupones aún no implementados")
def test_aplicar_cupon(carrito_lleno):
    ...

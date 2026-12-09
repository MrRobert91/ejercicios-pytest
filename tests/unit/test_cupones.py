"""PASO 1 · Tests unitarios de tienda/cupones.py

Cómo trabajar (TDD):
  1. Escribe un test y borra su línea pytest.skip(...).
  2. Ejecútalo y míralo fallar (rojo): saldrá NotImplementedError.
  3. Implementa la función en tienda/cupones.py hasta que pase (verde).

Ejecuta solo este fichero con:
    pytest tests/unit/test_cupones.py -v
"""
import pytest

from tienda.cupones import CuponInvalidoError, buscar_descuento, normalizar_codigo  # noqa: F401


# TODO 1.3 ─ Tu primer test: normalizar_codigo pasa a mayúsculas.
# Ejemplo de un test parecido (tests/unit/test_precios.py):
#
#     def test_descuento_del_20_por_ciento():
#         assert aplicar_descuento(1000, 20) == 800
#
# Comprueba que normalizar_codigo("bienvenida10") devuelve "BIENVENIDA10".
def test_normalizar_pasa_a_mayusculas():
    pytest.skip("TODO 1.3")


# TODO 1.4 ─ Parametriza normalizar_codigo con varios casos.
# El primer caso ya está. Añade al menos 3 más a la lista, por ejemplo:
#     ("  VIP50  ", "VIP50")             espacios a los lados
#     ("Verano20", "VERANO20")           mayúsculas y minúsculas mezcladas
#     (" bienvenida10\n", "BIENVENIDA10") salto de línea al final
# Después escribe el assert (una línea) y borra el pytest.skip.
@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("bienvenida10", "BIENVENIDA10"),
        # TODO 1.4: añade aquí tus casos
    ],
)
def test_normalizar_codigo(entrada, esperado):
    pytest.skip("TODO 1.4")


# TODO 1.5 ─ Parametriza buscar_descuento con los TRES cupones válidos.
# Los tienes en el diccionario CUPONES de tienda/cupones.py.
# Ejemplo de un caso:  ("BIENVENIDA10", 10)
@pytest.mark.parametrize(
    "codigo, esperado",
    [
        # TODO 1.5: añade aquí los tres cupones
    ],
)
def test_buscar_descuento_cupones_validos(codigo, esperado):
    pytest.skip("TODO 1.5")


# TODO 1.6 ─ buscar_descuento también acepta códigos "mal escritos".
# Comprueba que buscar_descuento("  vip50 ") devuelve 50.
def test_buscar_descuento_normaliza_el_codigo():
    pytest.skip("TODO 1.6")


# TODO 1.7 ─ Un cupón que no existe lanza CuponInvalidoError.
# Ejemplo de un test parecido (tests/unit/test_precios.py):
#
#     with pytest.raises(ValueError, match="entre 0 y 100"):
#         aplicar_descuento(100, 150)
#
# Usa pytest.raises con CuponInvalidoError y match="no existe".
def test_cupon_inexistente_lanza_error():
    pytest.skip("TODO 1.7")


# TODO 1.8 ─ Combina parametrize + pytest.raises con varios códigos inválidos.
# Ideas: "" (vacío), "BIENVENIDA" (incompleto), "BIENVENIDA100" (casi),
#        "GRATIS" (inventado).
@pytest.mark.parametrize(
    "codigo",
    [
        # TODO 1.8: añade aquí al menos 3 códigos inválidos
    ],
)
def test_codigos_invalidos(codigo):
    pytest.skip("TODO 1.8")

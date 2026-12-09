"""PASO 3 · Tests de integración de RepositorioCupones con SQLite real.

Antes de empezar:
  - Implementa TODO 3.1 y 3.2 en tienda/repositorio_cupones.py.
  - Implementa la fixture repo_cupones (TODO 3.3) en
    tests/integration/conftest.py.

Mira tests/integration/test_repositorio.py: son tests muy parecidos.

Ejecuta solo los tests de integración con:
    pytest -m integracion -v
"""
import sqlite3  # noqa: F401

import pytest

from tienda.repositorio_cupones import RepositorioCupones  # noqa: F401

# Marca TODOS los tests de este fichero como de integración.
pytestmark = pytest.mark.integracion


# TODO 3.4 ─ En una BD recién creada ningún cupón está usado.
# Comprueba que repo_cupones.esta_usado("BIENVENIDA10", "ana@mail.com")
# es False.
def test_cupon_nuevo_no_esta_usado(repo_cupones):
    pytest.skip("TODO 3.4")


# TODO 3.5 ─ Ida y vuelta: lo que se marca, se lee.
# Marca ("BIENVENIDA10", "ana@mail.com") como usado y comprueba que
# esta_usado devuelve True.
def test_marcar_y_comprobar(repo_cupones):
    pytest.skip("TODO 3.5")


# TODO 3.6 ─ Usar un cupón no afecta a OTROS clientes ni a OTROS cupones.
# Marca ("BIENVENIDA10", "ana@mail.com") y comprueba que:
#   - ("BIENVENIDA10", "luis@mail.com") NO está usado
#   - ("VERANO20", "ana@mail.com") NO está usado
def test_el_uso_es_por_cliente_y_por_cupon(repo_cupones):
    pytest.skip("TODO 3.6")


# TODO 3.7 ─ La BD no deja marcar dos veces lo mismo.
# Marca ("VIP50", "ana@mail.com") dos veces: la segunda debe lanzar
# sqlite3.IntegrityError (usa pytest.raises).
def test_no_se_puede_marcar_dos_veces(repo_cupones):
    pytest.skip("TODO 3.7")


# TODO 3.8 ─ Los datos sobreviven a cerrar y reabrir la conexión.
# Este no usa la fixture: crea tú los repositorios con tmp_path.
#   1. ruta = tmp_path / "cupones.db"
#   2. Crea RepositorioCupones(ruta), marca un cupón y ciérralo.
#   3. Crea OTRO RepositorioCupones(ruta) y comprueba que sigue usado.
#   4. Cierra el segundo.
# Copia la idea de test_datos_persisten_tras_reconectar en
# tests/integration/test_repositorio.py.
def test_datos_persisten_tras_reconectar(tmp_path):
    pytest.skip("TODO 3.8")

"""PASO 3 · Tests de integración de RepositorioCupones con SQLite real (SOLUCIÓN)."""
import sqlite3

import pytest

from tienda.repositorio_cupones import RepositorioCupones

pytestmark = pytest.mark.integracion


# SOLUCIÓN 3.4
def test_cupon_nuevo_no_esta_usado(repo_cupones):
    assert repo_cupones.esta_usado("BIENVENIDA10", "ana@mail.com") is False


# SOLUCIÓN 3.5
def test_marcar_y_comprobar(repo_cupones):
    repo_cupones.marcar_usado("BIENVENIDA10", "ana@mail.com")
    assert repo_cupones.esta_usado("BIENVENIDA10", "ana@mail.com") is True


# SOLUCIÓN 3.6
def test_el_uso_es_por_cliente_y_por_cupon(repo_cupones):
    repo_cupones.marcar_usado("BIENVENIDA10", "ana@mail.com")
    assert repo_cupones.esta_usado("BIENVENIDA10", "luis@mail.com") is False
    assert repo_cupones.esta_usado("VERANO20", "ana@mail.com") is False


# SOLUCIÓN 3.7
def test_no_se_puede_marcar_dos_veces(repo_cupones):
    repo_cupones.marcar_usado("VIP50", "ana@mail.com")
    with pytest.raises(sqlite3.IntegrityError):
        repo_cupones.marcar_usado("VIP50", "ana@mail.com")


# SOLUCIÓN 3.8
def test_datos_persisten_tras_reconectar(tmp_path):
    ruta = tmp_path / "cupones.db"
    primero = RepositorioCupones(ruta)
    primero.marcar_usado("VERANO20", "ana@mail.com")
    primero.cerrar()

    segundo = RepositorioCupones(ruta)
    assert segundo.esta_usado("VERANO20", "ana@mail.com") is True
    segundo.cerrar()


# SOLUCIÓN BONUS B.4
def test_contar_usos(repo_cupones):
    assert repo_cupones.contar_usos("BIENVENIDA10") == 0
    repo_cupones.marcar_usado("BIENVENIDA10", "ana@mail.com")
    repo_cupones.marcar_usado("BIENVENIDA10", "luis@mail.com")
    repo_cupones.marcar_usado("VERANO20", "ana@mail.com")
    assert repo_cupones.contar_usos("BIENVENIDA10") == 2

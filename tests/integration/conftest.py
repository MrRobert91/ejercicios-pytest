import pytest

from tienda.repositorio import RepositorioPedidos
from tienda.repositorio_cupones import RepositorioCupones


@pytest.fixture
def repo(tmp_path):
    repositorio = RepositorioPedidos(tmp_path / "pedidos.db")
    yield repositorio
    repositorio.cerrar()


@pytest.fixture
def repo_cupones(tmp_path):
    """Un RepositorioCupones con una BD nueva para cada test (SOLUCIÓN 3.3)."""
    repositorio = RepositorioCupones(tmp_path / "cupones.db")
    yield repositorio
    repositorio.cerrar()

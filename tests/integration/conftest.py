import pytest

from tienda.repositorio import RepositorioPedidos
from tienda.repositorio_cupones import RepositorioCupones  # noqa: F401


@pytest.fixture
def repo(tmp_path):
    repositorio = RepositorioPedidos(tmp_path / "pedidos.db")
    yield repositorio
    repositorio.cerrar()


@pytest.fixture
def repo_cupones(tmp_path):
    """TODO 3.3: un RepositorioCupones con una BD nueva para cada test.

    Copia la idea de la fixture `repo` de justo encima:
      1. Crea RepositorioCupones(tmp_path / "cupones.db").
      2. Entrégalo con yield.
      3. Después del yield, ciérralo con .cerrar().
    Y borra la línea pytest.skip(...).
    """
    pytest.skip("TODO 3.3: implementa la fixture repo_cupones en tests/integration/conftest.py")

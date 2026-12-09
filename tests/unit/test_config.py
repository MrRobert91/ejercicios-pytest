from tienda.config import moneda


def test_moneda_por_defecto(monkeypatch):
    monkeypatch.delenv("TIENDA_MONEDA", raising=False)
    assert moneda() == "EUR"


def test_moneda_desde_entorno(monkeypatch):
    monkeypatch.setenv("TIENDA_MONEDA", "USD")
    assert moneda() == "USD"

# Reto práctico · Testing con Pytest: cupones de descuento

> ✅ **Rama `solucion`**: aquí está el reto resuelto, incluidos los bonus.
> Con todo implementado: `pytest` → 61 passed · `pytest -m aceptacion` → 21 passed.

Reto final de la masterclass **“Testing con Pytest: tests unitarios y de integración”**.

Seguimos con la tienda online de Ana. Después del susto del viernes, la tienda
quiere lanzar **cupones de descuento**:

- `BIENVENIDA10` resta un 10 %, `VERANO20` un 20 % y `VIP50` un 50 %.
- El cliente puede escribir el código como quiera: `" bienvenida10 "` también vale.
- Solo se puede aplicar **un cupón por carrito**.
- Cada cliente (identificado por su email) puede usar cada cupón **una sola vez**.
  Los cupones usados se guardan en una base de datos SQLite.

Tu trabajo es **implementar el código y escribir sus tests**. Todo lo demás
ya está preparado: el proyecto funciona desde el primer minuto y solo tienes
que rellenar los huecos marcados con `TODO`.

⏱️ Duración estimada: 30–45 minutos (más el bonus, si te sobra tiempo).

---

## 1. Puesta en marcha

```bash
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

Al empezar deberías ver todo en verde, con muchos tests en `s` (*skipped*):

```
19 passed, 29 skipped, 21 deselected
```

(Los 21 *deselected* son los tests de aceptación, que se lanzan aparte al final.)

Los `s` son los tests que tienes que escribir tú. Tu objetivo es que
**desaparezcan todos los `s`** y todo siga en verde.

## 2. Cómo trabajar

Cada test pendiente tiene un comentario `TODO X.Y` que explica qué comprobar
y una línea `pytest.skip("TODO X.Y")`. Para cada uno:

1. Escribe el test y **borra su línea `pytest.skip(...)`**.
2. Ejecútalo y **míralo fallar** (rojo): normalmente verás `NotImplementedError`.
3. Implementa el código del `TODO` correspondiente en `tienda/` hasta que pase (verde).
4. Vuelve a lanzar `pytest` para comprobar que no has roto nada.

Busca todos los TODO con:

```bash
grep -rn "TODO" tienda tests
```

## 3. Los pasos

| Paso | Qué implementas (`tienda/`) | Qué tests escribes (`tests/`) | Qué practicas |
|---|---|---|---|
| **1** | `cupones.py` → TODO 1.1 `normalizar_codigo`, 1.2 `buscar_descuento` | `unit/test_cupones.py` → TODO 1.3 a 1.8 | `assert`, `parametrize`, `pytest.raises` |
| **2** | `carrito.py` → TODO 2.1 `aplicar_cupon`, 2.2 `total`, 2.3 `quitar_cupon` | `conftest.py` → TODO 2.4 (fixture) · `unit/test_carrito_cupones.py` → 2.5 a 2.10 · `unit/test_carrito.py` → 2.11 | fixtures que usan fixtures |
| **3** | `repositorio_cupones.py` → TODO 3.1 `marcar_usado`, 3.2 `esta_usado` | `integration/conftest.py` → TODO 3.3 (fixture con `yield`) · `integration/test_repositorio_cupones.py` → 3.4 a 3.8 | tests de integración, `tmp_path`, SQLite |
| **4** | `checkout.py` → TODO 4.1 `finalizar_compra_con_cupon` | `unit/test_checkout_cupones.py` → 4.2 a 4.6 · `integration/test_compra_con_cupon.py` → 4.7 a 4.9 | `Mock`, `side_effect`, flujo completo |
| **5** | — | — | ver abajo |

### Paso 5: comprobación final

```bash
pytest -v                                         # todo verde, sin "s"
pytest -m integracion -v                          # solo integración
pytest tests/unit                                 # solo unitarios (rápidos)
pytest --cov=tienda --cov-report=term-missing     # cobertura
pytest -m aceptacion -v                           # corrección final del reto
```

Los tests de **aceptación** (`tests/aceptacion/test_reto.py`) los hemos escrito
nosotros y comprueban tu código de forma independiente. **No los modifiques.**
Si pasan todos, tu implementación cumple el enunciado.

## 4. Bonus (si te sobra tiempo)

Está todo en `tests/unit/test_bonus.py`:

- **B.1** `comprobar_importe_minimo` en `tienda/cupones.py`: `VIP50` solo vale
  para carritos de 100 € o más.
- **B.2** Llámala desde `Carrito.aplicar_cupon`.
- **B.3** Escribe sus tests.
- **B.4** `contar_usos` en `tienda/repositorio_cupones.py` y su test de integración.

## 5. Chuleta

```python
# Comprobar un valor
assert carrito.total() == 108.0

# Comprobar que se lanza una excepción
with pytest.raises(CuponInvalidoError, match="no existe"):
    buscar_descuento("GRATIS")

# Varios casos con un solo test
@pytest.mark.parametrize("codigo, esperado", [("VIP50", 50), ("VERANO20", 20)])
def test_algo(codigo, esperado):
    assert buscar_descuento(codigo) == esperado

# Fixture con limpieza
@pytest.fixture
def recurso(tmp_path):
    r = Recurso(tmp_path / "datos.db")
    yield r
    r.cerrar()

# Mock
pasarela = Mock()
pasarela.cobrar.return_value = "PAY-123"
pasarela.cobrar.side_effect = TimeoutError("caída")
pasarela.cobrar.assert_called_once_with(108.0, "4242")
pasarela.cobrar.assert_not_called()
```

## 6. Estructura

```
tienda/
├── precios.py              aplicar_descuento (de la masterclass)
├── carrito.py              Carrito            ← PASO 2
├── cupones.py              catálogo y errores ← PASO 1 (+ bonus)
├── repositorio.py          RepositorioPedidos (de la masterclass)
├── repositorio_cupones.py  RepositorioCupones ← PASO 3 (+ bonus)
├── checkout.py             finalizar_compra   ← PASO 4
├── pagos.py                PasarelaPago real (nunca se usa en tests)
└── config.py
tests/
├── conftest.py             carrito, carrito_lleno, carrito_con_cupon ← TODO 2.4
├── unit/                   tests unitarios (rápidos, sin BD)
├── integration/            tests con SQLite real  (conftest: repo_cupones ← TODO 3.3)
└── aceptacion/             corrección final (no tocar)
```

La rama **`solucion`** de este repositorio contiene el reto resuelto. ¡Intenta
no mirarla hasta haberlo terminado!

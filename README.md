# Reto práctico · Testing con Pytest: cupones de descuento

> ✅ **Rama `solucion`**: aquí está el reto resuelto, incluidos los bonus.
> Con todo implementado: `pytest` → 61 passed · `pytest -m aceptacion` → 21 passed.

Reto final de la masterclass **“Testing con Pytest: tests unitarios y de integración”**.

Esta guía explica paso a paso todo lo que necesitas: cómo descargar el proyecto,
cómo abrirlo en VS Code, qué tienes que rellenar y cómo lanzar los tests.

⏱️ **Duración estimada:** 30–45 minutos (más el bonus, si te sobra tiempo).

---

## Índice

1. [La historia: ¿qué vamos a construir?](#1-la-historia-qué-vamos-a-construir)
2. [Qué necesitas instalado](#2-qué-necesitas-instalado)
3. [Descargar el proyecto](#3-descargar-el-proyecto)
4. [Abrirlo en VS Code](#4-abrirlo-en-vs-code)
5. [Crear el entorno virtual e instalar pytest](#5-crear-el-entorno-virtual-e-instalar-pytest)
6. [Comprobar que todo funciona](#6-comprobar-que-todo-funciona)
7. [Cómo está organizado el proyecto](#7-cómo-está-organizado-el-proyecto)
8. [Cómo se trabaja en el reto](#8-cómo-se-trabaja-en-el-reto)
9. [Qué tienes que rellenar: los TODO paso a paso](#9-qué-tienes-que-rellenar-los-todo-paso-a-paso)
10. [Cómo lanzar los tests](#10-cómo-lanzar-los-tests)
11. [Comprobación final: tests de aceptación y cobertura](#11-comprobación-final-tests-de-aceptación-y-cobertura)
12. [Guardar tu trabajo con Git](#12-guardar-tu-trabajo-con-git)
13. [Problemas frecuentes](#13-problemas-frecuentes)
14. [Chuleta de pytest](#14-chuleta-de-pytest)
15. [La solución](#15-la-solución)

---

## 1. La historia: ¿qué vamos a construir?

Seguimos con la tienda online de Ana. Después del susto del viernes (aquel
descuento que convertía un portátil de 1.000 € en −19.000 €), ahora la tienda
quiere lanzar **cupones de descuento**:

| Cupón | Descuento |
|---|---|
| `BIENVENIDA10` | 10 % |
| `VERANO20` | 20 % |
| `VIP50` | 50 % |

Reglas de negocio:

- El cliente puede escribir el código como quiera: `" bienvenida10 "` también vale.
- Solo se puede aplicar **un cupón por carrito**.
- Cada cliente (identificado por su email) puede usar cada cupón **una sola vez**.
  Los cupones usados se guardan en una base de datos **SQLite**.
- Si el pago falla, el cupón **no** se gasta.

Tu trabajo es **implementar ese código y escribir sus tests**. Todo lo demás
ya está preparado: el proyecto funciona desde el primer minuto y solo tienes
que rellenar los huecos marcados con `TODO`.

---

## 2. Qué necesitas instalado

| Herramienta | Para qué | Cómo comprobarlo |
|---|---|---|
| **Python 3.10 o superior** | Ejecutar el código | `python --version` (o `python3 --version`) |
| **Git** | Descargar el proyecto y guardar tu trabajo | `git --version` |
| **VS Code** | Editar el código y lanzar los tests | Ábrelo 🙂 |
| Extensión **Python** de Microsoft para VS Code | Ejecutar y depurar tests desde el editor | VS Code te la ofrecerá al abrir el proyecto |

> 💡 En Linux y macOS el comando suele ser `python3`; en Windows, `python` o `py`.
> En esta guía escribimos `python`: usa el que funcione en tu equipo.

---

## 3. Descargar el proyecto

Elige **una** de estas tres opciones.

### Opción A · Clonar con Git (recomendada)

```bash
git clone https://github.com/MrRobert91/ejercicios-pytest.git
cd ejercicios-pytest
```

### Opción B · Hacer un fork (si quieres subir tu solución a tu GitHub)

1. Entra en <https://github.com/MrRobert91/ejercicios-pytest>.
2. Pulsa **Fork** (arriba a la derecha) → **Create fork**.
   Deja marcada la casilla *Copy the `main` branch only*.
3. Clona **tu** fork (cambia `TU_USUARIO` por tu usuario de GitHub):

```bash
git clone https://github.com/TU_USUARIO/ejercicios-pytest.git
cd ejercicios-pytest
```

### Opción C · Descargar un ZIP (sin Git)

1. Entra en <https://github.com/MrRobert91/ejercicios-pytest>.
2. Pulsa el botón verde **Code** → **Download ZIP**.
3. Descomprime el ZIP en una carpeta de tu ordenador.

> ⚠️ Trabaja siempre en la rama **`main`**: es la que tiene los ejercicios.
> La rama `solucion` tiene el reto resuelto: no la mires hasta terminar.

---

## 4. Abrirlo en VS Code

1. Abre VS Code.
2. **File → Open Folder…** (Archivo → Abrir carpeta…) y elige la carpeta
   `ejercicios-pytest` (la que contiene este `README.md`).
   - Desde la terminal también puedes hacerlo con: `code .`
3. Si VS Code pregunta *“Do you trust the authors of the files in this folder?”*,
   pulsa **Yes, I trust the authors**.
4. Si te sugiere instalar las **extensiones recomendadas** (Python, Pylance),
   acepta. El proyecto ya incluye la configuración de VS Code en la carpeta
   `.vscode/` para que los tests se detecten solos.

> ⚠️ Abre la carpeta **raíz** del proyecto, no una subcarpeta como `tienda/` o
> `tests/`. Si no, los imports y los tests no funcionarán.

Para abrir una terminal dentro de VS Code: **Terminal → New Terminal**
(o `Ctrl + ñ` / `` Ctrl + ` ``). Se abrirá ya situada en la carpeta del proyecto.

---

## 5. Crear el entorno virtual e instalar pytest

Un **entorno virtual** (`.venv`) es una carpeta con un Python propio para este
proyecto, para no mezclar sus librerías con las de otros.

En la terminal de VS Code:

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**Windows (CMD)**

```bat
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

Sabrás que el entorno está activo porque la línea de la terminal empieza por `(.venv)`.

Después, dile a VS Code que use ese Python:

1. `Ctrl + Shift + P` (en macOS `Cmd + Shift + P`).
2. Escribe **Python: Select Interpreter** y pulsa Enter.
3. Elige el que pone **`.venv`** (Recommended).

> 💡 Cada vez que abras una terminal nueva tendrás que activar el entorno
> (`source .venv/bin/activate` o `.venv\Scripts\Activate.ps1`). VS Code suele
> hacerlo solo si has seleccionado el intérprete.

---

## 6. Comprobar que todo funciona

Con el entorno activado, lanza:

```bash
pytest
```

Deberías ver **todo en verde**, con muchos tests marcados con `s` (*skipped*,
saltados):

```
19 passed, 29 skipped, 21 deselected
```

- **19 passed**: tests que ya existían (los de la masterclass). Tienen que
  seguir en verde durante todo el reto.
- **29 skipped**: los tests que tienes que escribir tú. **Tu objetivo es que
  no quede ninguno.**
- **21 deselected**: los tests de aceptación (la corrección final). No se
  ejecutan por defecto; los lanzarás al terminar (sección 11).

Si en lugar de esto ves un error, ve a [Problemas frecuentes](#13-problemas-frecuentes).

---

## 7. Cómo está organizado el proyecto

```
ejercicios-pytest/
├── tienda/                       ← EL CÓDIGO DE LA TIENDA
│   ├── precios.py                aplicar_descuento (de la masterclass, ya hecho)
│   ├── cupones.py                catálogo de cupones y errores   ← PASO 1 (+ bonus)
│   ├── carrito.py                Carrito                         ← PASO 2
│   ├── repositorio.py            RepositorioPedidos (ya hecho)
│   ├── repositorio_cupones.py    RepositorioCupones (SQLite)     ← PASO 3 (+ bonus)
│   ├── checkout.py               finalizar_compra...             ← PASO 4
│   ├── pagos.py                  pasarela de pago real (nunca se usa en tests)
│   └── config.py
├── tests/                        ← LOS TESTS
│   ├── conftest.py               fixtures: carrito, carrito_lleno, carrito_con_cupon ← TODO 2.4
│   ├── unit/                     tests unitarios (rápidos, sin base de datos)
│   │   ├── test_cupones.py               ← PASO 1
│   │   ├── test_carrito_cupones.py       ← PASO 2
│   │   ├── test_carrito.py               ← PASO 2 (TODO 2.11)
│   │   ├── test_checkout_cupones.py      ← PASO 4 (con Mock)
│   │   ├── test_bonus.py                 ← BONUS
│   │   └── test_precios.py, test_checkout.py, test_config.py   (ya hechos: ejemplos)
│   ├── integration/              tests con SQLite real
│   │   ├── conftest.py                   fixtures: repo, repo_cupones ← TODO 3.3
│   │   ├── test_repositorio_cupones.py   ← PASO 3
│   │   ├── test_compra_con_cupon.py      ← PASO 4 (flujo completo)
│   │   └── test_repositorio.py           (ya hecho: ejemplo)
│   └── aceptacion/
│       └── test_reto.py          corrección final — NO LO MODIFIQUES
├── .vscode/                      configuración de VS Code para pytest
├── pyproject.toml                configuración de pytest (marcadores, rutas…)
├── requirements.txt              dependencias: pytest y pytest-cov
└── README.md                     esta guía
```

> 💡 Los ficheros marcados como *ya hechos* son tus **ejemplos**: cada TODO te
> indica en cuál fijarte para copiar el patrón.

---

## 8. Cómo se trabaja en el reto

Cada cosa que tienes que hacer está marcada con un comentario **`TODO X.Y`**
(por ejemplo `TODO 1.3`). Hay de dos tipos:

**a) TODO de código** (en `tienda/`). La función existe pero solo lanza un error:

```python
def normalizar_codigo(codigo: str) -> str:
    """...explicación, ejemplos y pistas..."""
    raise NotImplementedError("TODO 1.1: implementa normalizar_codigo")
```

👉 Lee el docstring (tiene ejemplos y pistas), **borra la línea `raise
NotImplementedError(...)`** y escribe tu implementación.

**b) TODO de test** (en `tests/`). El test existe, explicado en comentarios,
pero se salta:

```python
# TODO 1.3 ─ Tu primer test: normalizar_codigo pasa a mayúsculas.
# Comprueba que normalizar_codigo("bienvenida10") devuelve "BIENVENIDA10".
def test_normalizar_pasa_a_mayusculas():
    pytest.skip("TODO 1.3")
```

👉 **Borra la línea `pytest.skip(...)`** y escribe el test en su lugar:

```python
def test_normalizar_pasa_a_mayusculas():
    assert normalizar_codigo("bienvenida10") == "BIENVENIDA10"
```

Algunos tests son **parametrizados** y tienen la lista de casos vacía o a medias.
Ahí, además, tienes que **añadir casos a la lista**:

```python
@pytest.mark.parametrize(
    "codigo, esperado",
    [
        # TODO 1.5: añade aquí los tres cupones
        ("BIENVENIDA10", 10),     # ← así se añade un caso
    ],
)
```

### El ciclo de trabajo (TDD: rojo → verde)

Para cada TODO de test:

1. 🔴 **Escribe el test** y borra su `pytest.skip(...)`.
2. 🔴 **Ejecútalo y míralo fallar.** Normalmente verás `NotImplementedError`:
   es normal, todavía no has escrito el código.
3. 🟢 **Implementa** el TODO de código correspondiente en `tienda/` hasta que pase.
4. 🟢 **Lanza todos los tests** (`pytest`) para comprobar que no has roto nada.
5. Pasa al siguiente TODO.

> 💡 Ve **en orden** (paso 1, 2, 3, 4). Cada paso usa lo que hiciste en el anterior.

### Cómo encontrar todos los TODO

- En VS Code: `Ctrl + Shift + F` (búsqueda en todos los ficheros) y escribe `TODO`.
- Desde la terminal: `grep -rn "TODO" tienda tests`

---

## 9. Qué tienes que rellenar: los TODO paso a paso

Usa esta lista para llevar la cuenta. Abre cada fichero y lee el comentario del
TODO: ahí tienes el detalle y un ejemplo.

### Paso 1 · Cupones (`assert`, `parametrize`, `pytest.raises`) — ~8 min

| TODO | Fichero | Qué hacer |
|---|---|---|
| ☐ 1.1 | `tienda/cupones.py` | `normalizar_codigo`: quitar espacios y pasar a mayúsculas |
| ☐ 1.2 | `tienda/cupones.py` | `buscar_descuento`: devolver el % o lanzar `CuponInvalidoError` |
| ☐ 1.3 | `tests/unit/test_cupones.py` | Primer test con `assert` |
| ☐ 1.4 | `tests/unit/test_cupones.py` | Añadir casos al `parametrize` de `normalizar_codigo` |
| ☐ 1.5 | `tests/unit/test_cupones.py` | `parametrize` con los tres cupones válidos |
| ☐ 1.6 | `tests/unit/test_cupones.py` | `buscar_descuento` acepta códigos “mal escritos” |
| ☐ 1.7 | `tests/unit/test_cupones.py` | `pytest.raises` con un cupón que no existe |
| ☐ 1.8 | `tests/unit/test_cupones.py` | `parametrize` + `pytest.raises` con varios códigos inválidos |

▶️ Comprobar: `pytest tests/unit/test_cupones.py -v`

### Paso 2 · Carrito con cupón (fixtures) — ~10 min

| TODO | Fichero | Qué hacer |
|---|---|---|
| ☐ 2.1 | `tienda/carrito.py` | `aplicar_cupon`: un solo cupón, validarlo y guardarlo normalizado |
| ☐ 2.2 | `tienda/carrito.py` | `total()`: aplicar el descuento del cupón |
| ☐ 2.3 | `tienda/carrito.py` | `quitar_cupon` |
| ☐ 2.4 | `tests/conftest.py` | Fixture `carrito_con_cupon` (usa la fixture `carrito_lleno`) |
| ☐ 2.5 – 2.10 | `tests/unit/test_carrito_cupones.py` | Tests del carrito con cupón |
| ☐ 2.11 | `tests/unit/test_carrito.py` | Quitar el `@pytest.mark.skip` de `test_aplicar_cupon` y completarlo |

▶️ Comprobar: `pytest tests/unit -v`

### Paso 3 · Cupones usados en SQLite (integración) — ~10 min

| TODO | Fichero | Qué hacer |
|---|---|---|
| ☐ 3.1 | `tienda/repositorio_cupones.py` | `marcar_usado`: `INSERT` + `commit` |
| ☐ 3.2 | `tienda/repositorio_cupones.py` | `esta_usado`: `SELECT` y devolver `True`/`False` |
| ☐ 3.3 | `tests/integration/conftest.py` | Fixture `repo_cupones` con `tmp_path` y `yield` |
| ☐ 3.4 – 3.8 | `tests/integration/test_repositorio_cupones.py` | Tests de integración con la BD real |

▶️ Comprobar: `pytest -m integracion -v`

### Paso 4 · Compra con cupón (Mock + flujo completo) — ~10 min

| TODO | Fichero | Qué hacer |
|---|---|---|
| ☐ 4.1 | `tienda/checkout.py` | `finalizar_compra_con_cupon` |
| ☐ 4.2 – 4.6 | `tests/unit/test_checkout_cupones.py` | Tests con `Mock`, `assert_called_once_with`, `side_effect` |
| ☐ 4.7 – 4.9 | `tests/integration/test_compra_con_cupon.py` | Flujo completo con SQLite real y una pasarela falsa |

▶️ Comprobar: `pytest -v`

### Paso 5 · Comprobación final — ~2 min

| | Qué hacer |
|---|---|
| ☐ | `pytest` → ningún `s` (skipped) y todo en verde |
| ☐ | `pytest -m aceptacion` → los 21 tests de aceptación en verde (sección 11) |
| ☐ | `pytest --cov=tienda --cov-report=term-missing` → revisar la cobertura |

### Bonus · Si te sobra tiempo

| TODO | Fichero | Qué hacer |
|---|---|---|
| ☐ B.1 | `tienda/cupones.py` | `comprobar_importe_minimo`: `VIP50` solo para carritos de 100 € o más |
| ☐ B.2 | `tienda/carrito.py` | Llamarla desde `aplicar_cupon` |
| ☐ B.3 | `tests/unit/test_bonus.py` | Sus tests |
| ☐ B.4 | `tienda/repositorio_cupones.py` | `contar_usos` y su test de integración |

---

## 10. Cómo lanzar los tests

### Desde la terminal

Con el entorno virtual activado y **desde la carpeta raíz del proyecto**:

| Comando | Qué hace |
|---|---|
| `pytest` | Lanza todos los tests (menos los de aceptación) |
| `pytest -v` | Igual, pero muestra el nombre y el resultado de cada test |
| `pytest -rs` | Muestra **por qué** se ha saltado cada test (qué TODO falta) |
| `pytest tests/unit/test_cupones.py -v` | Solo un fichero |
| `pytest tests/unit/test_cupones.py::test_normalizar_pasa_a_mayusculas` | Un solo test |
| `pytest -k cupon` | Solo los tests cuyo nombre contiene “cupon” |
| `pytest -x` | Se para en el primer fallo |
| `pytest --lf` | Repite solo los que fallaron la última vez |
| `pytest tests/unit` | Solo los unitarios (rápidos) |
| `pytest -m integracion` | Solo los de integración (SQLite) |
| `pytest -m aceptacion -v` | Corrección final del reto |
| `pytest --cov=tienda --cov-report=term-missing` | Cobertura de código |

Qué significa cada símbolo en la salida:

| Símbolo | Significado |
|---|---|
| `.` | El test pasa ✅ |
| `F` | El test falla ❌ (el `assert` no se cumple) |
| `E` | Error al preparar el test (por ejemplo, en una fixture) |
| `s` | Test saltado (todavía tiene su `pytest.skip`) |

### Desde VS Code (panel de Testing)

1. Pulsa el icono del **matraz** 🧪 (*Testing*) en la barra lateral izquierda.
2. Verás el árbol de tests (`tests → unit → test_cupones.py → …`).
   Si no aparece, pulsa el botón **Refresh Tests** (flecha circular) o mira
   [Problemas frecuentes](#13-problemas-frecuentes).
3. Pulsa ▶️ junto a un test, un fichero o una carpeta para ejecutarlo.
4. El resultado aparece con un icono: ✅ pasa, ❌ falla, ⏭️ saltado.
5. Haz clic en un test fallido para ver el error.

También puedes ejecutar un test **directamente en el fichero**: encima de cada
`def test_...` aparece un icono ▶️ en el margen izquierdo.

> ⚠️ Si cambias una fixture o un `parametrize`, pulsa **Refresh Tests** para que
> VS Code vuelva a descubrir los tests.

### Depurar un test (opcional, muy útil)

1. Haz clic a la izquierda del número de línea para poner un **punto de
   ruptura** (aparece un punto rojo).
2. Clic derecho sobre el ▶️ del test → **Debug Test**.
3. La ejecución se para en esa línea y puedes ver el valor de cada variable
   en el panel izquierdo.

### Cómo leer un fallo

```
    def test_normalizar_pasa_a_mayusculas():
>       assert normalizar_codigo("bienvenida10") == "BIENVENIDA10"
E       AssertionError: assert 'bienvenida10' == 'BIENVENIDA10'
```

- La línea con `>` es la que ha fallado.
- Las líneas con `E` explican el error: esperabas `'BIENVENIDA10'` y tu
  función devolvió `'bienvenida10'`.
- Si ves `NotImplementedError: TODO 1.1 …`, es que todavía no has implementado
  la función del TODO 1.1.

---

## 11. Comprobación final: tests de aceptación y cobertura

Los tests de **aceptación** (`tests/aceptacion/test_reto.py`) los hemos
escrito nosotros y comprueban tu código de `tienda/` de forma independiente a
tus tests. **No los modifiques.**

```bash
pytest -m aceptacion -v
```

- Al empezar fallan los 21 (es normal: no hay nada implementado).
- Cuando termines los pasos 1–4 deben pasar **los 21**. Si es así, tu código
  cumple el enunciado. 🎉
- Los bonus no se evalúan aquí.

Y la cobertura de código:

```bash
pytest --cov=tienda --cov-report=term-missing
```

La columna `Missing` indica qué líneas no ha ejecutado ningún test. Lo normal
es que solo quede sin cubrir `tienda/pagos.py`: es la pasarela de pago real y
en los tests siempre la sustituimos por un doble.

---

## 12. Guardar tu trabajo con Git

Haz un commit cada vez que termines un paso, así no pierdes nada:

```bash
git add .
git commit -m "Paso 1: cupones"
```

También puedes hacerlo desde VS Code: icono de **Source Control** (las ramitas)
→ escribe un mensaje → **Commit**.

Si hiciste un **fork** (opción B), súbelo a tu GitHub con:

```bash
git push
```

> 💡 Si clonaste el repositorio original (opción A), no podrás hacer `push`
> porque no es tuyo: tus commits se quedan en tu ordenador. Para subirlo,
> haz un fork y usa ese.

---

## 13. Problemas frecuentes

**`pytest: command not found` / `"pytest" no se reconoce como un comando`**
El entorno virtual no está activado. Actívalo (sección 5) y vuelve a probar.
También puedes usar `python -m pytest` en lugar de `pytest`.

**`ModuleNotFoundError: No module named 'tienda'`**
Estás lanzando pytest desde otra carpeta. Ve a la carpeta raíz del proyecto
(la que tiene `pyproject.toml`) y lánzalo desde ahí.

**`ModuleNotFoundError: No module named 'pytest'`**
No has instalado las dependencias en el entorno virtual:
`pip install -r requirements.txt` (con el entorno activado).

**En Windows, PowerShell no deja activar el entorno** (*la ejecución de scripts
está deshabilitada*). Ejecuta una vez:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y vuelve a activarlo.
O usa la terminal CMD con `.venv\Scripts\activate.bat`.

**VS Code no muestra los tests en el panel de Testing**
1. Comprueba que has elegido el intérprete `.venv` (sección 5).
2. Comprueba que has abierto la carpeta raíz del proyecto (sección 4).
3. Pulsa **Refresh Tests**. Si sigue sin salir, abre la pestaña **Output** →
   **Python** para ver el error.

**Un test sigue saltándose (`s`) aunque ya he borrado su `pytest.skip`**
Seguramente usa una fixture que todavía se salta, como `carrito_con_cupon`
(TODO 2.4) o `repo_cupones` (TODO 3.3). Lanza `pytest -rs` y verás el motivo.

**Aparece un test con `[NOTSET]` saltado** (*got empty parameter set*)
Es un test parametrizado cuya lista de casos sigue vacía: añade los casos
que pide su TODO.

**`fixture 'xxx' not found`**
Has escrito mal el nombre del parámetro del test, o la fixture está en un
`conftest.py` al que ese test no llega (las de `tests/integration/conftest.py`
solo las ven los tests de integración).

**Los tests de antes (`test_carrito.py`, `test_checkout.py`) han empezado a fallar**
Has roto algo que ya funcionaba. Revisa el último cambio, sobre todo el
`total()` del carrito (TODO 2.2).

---

## 14. Chuleta de pytest

```python
import pytest
from unittest.mock import Mock

# Comprobar un valor
assert carrito.total() == 108.0
assert carrito.cupon is None

# Comprobar que se lanza una excepción
with pytest.raises(CuponInvalidoError, match="no existe"):
    buscar_descuento("GRATIS")

# Varios casos con un solo test
@pytest.mark.parametrize("codigo, esperado", [("VIP50", 50), ("VERANO20", 20)])
def test_algo(codigo, esperado):
    assert buscar_descuento(codigo) == esperado

# Fixture que usa otra fixture
@pytest.fixture
def carrito_lleno(carrito):
    carrito.agregar("teclado", 50.0, 2)
    return carrito

# Fixture con limpieza (yield)
@pytest.fixture
def recurso(tmp_path):
    r = Recurso(tmp_path / "datos.db")   # setup
    yield r                              # aquí se ejecuta el test
    r.cerrar()                           # teardown

# Mock
pasarela = Mock()
pasarela.cobrar.return_value = "PAY-123"           # qué devuelve
pasarela.cobrar.side_effect = TimeoutError("caída") # que lance un error
pasarela.cobrar.assert_called_once_with(108.0, "4242")
pasarela.cobrar.assert_not_called()
```

---

## 15. La solución

La rama **`solucion`** de este repositorio contiene el reto resuelto, bonus
incluidos. ¡Intenta no mirarla hasta haberlo terminado!

Cuando acabes, puedes verla directamente en GitHub: en
<https://github.com/MrRobert91/ejercicios-pytest> cambia de rama con el
selector **main ▾** → **solucion**.

O compararla con tu código desde la terminal (si clonaste el repositorio original):

```bash
git fetch origin
git diff main origin/solucion -- tienda tests
```

Si trabajas en un fork, añade antes el repositorio original como `upstream`:

```bash
git remote add upstream https://github.com/MrRobert91/ejercicios-pytest.git
git fetch upstream
git diff main upstream/solucion -- tienda tests
```

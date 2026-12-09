from tienda.cupones import (
    CuponYaAplicadoError,
    buscar_descuento,
    comprobar_importe_minimo,
    normalizar_codigo,
)
from tienda.precios import aplicar_descuento


class Carrito:
    """Carrito de la compra.

    PASO 2 del reto. Aquí implementas:
        - TODO 2.1  aplicar_cupon
        - TODO 2.2  total() teniendo en cuenta el cupón
        - TODO 2.3  quitar_cupon

    Sus tests los escribes en tests/unit/test_carrito_cupones.py.
    """

    def __init__(self):
        self.lineas = []
        # Código del cupón aplicado (ya normalizado) o None si no hay cupón.
        self.cupon = None

    def agregar(self, producto, precio, cantidad=1):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        self.lineas.append((producto, precio, cantidad))

    def subtotal(self):
        """Suma de precio * cantidad de todas las líneas, sin descuentos."""
        return sum(precio * cant for _, precio, cant in self.lineas)

    def aplicar_cupon(self, codigo):
        """Aplica un cupón al carrito.

        TODO 2.1
        1. Si el carrito YA tiene un cupón (self.cupon no es None), lanza
           CuponYaAplicadoError. Solo se permite un cupón por carrito.
        2. Comprueba que el cupón existe llamando a buscar_descuento(codigo).
           No hace falta un if: si no existe, buscar_descuento ya lanza
           CuponInvalidoError por ti y self.cupon se queda en None.
        3. Guarda el código NORMALIZADO en self.cupon.

        Ejemplo:
            carrito.aplicar_cupon(" bienvenida10 ")
            carrito.cupon  -> "BIENVENIDA10"

        BONUS B.2 (cuando acabes todo lo demás): antes de guardar el cupón,
        llama a comprobar_importe_minimo(codigo, self.subtotal()).
        Tendrás que importarla arriba desde tienda.cupones.
        """
        if self.cupon is not None:
            raise CuponYaAplicadoError("El carrito ya tiene un cupón aplicado")
        buscar_descuento(codigo)
        comprobar_importe_minimo(codigo, self.subtotal())  # BONUS B.2
        self.cupon = normalizar_codigo(codigo)

    def quitar_cupon(self):
        """Quita el cupón del carrito.

        TODO 2.3
        Vuelve a dejar self.cupon a None. Una línea.
        """
        self.cupon = None

    def total(self, descuento=0):
        """Total a pagar.

        TODO 2.2
        Ahora mismo ignora el cupón. Cámbialo para que:
          - si hay cupón (self.cupon no es None) y no se pasa un descuento
            explícito (descuento == 0), use el porcentaje del cupón:
                descuento = buscar_descuento(self.cupon)
          - en cualquier otro caso, funcione igual que ahora.

        Ejemplo con un carrito de 120 €:
            carrito.total()              -> 120.0  (sin cupón)
            carrito.aplicar_cupon("BIENVENIDA10")
            carrito.total()              -> 108.0  (10 % de descuento)

        Cuidado: los tests que ya existen (tests/unit/test_carrito.py)
        tienen que seguir pasando.
        """
        if self.cupon is not None and descuento == 0:
            descuento = buscar_descuento(self.cupon)
        return aplicar_descuento(self.subtotal(), descuento)

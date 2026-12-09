from tienda.cupones import CuponYaUsadoError


def finalizar_compra(carrito, pasarela, repo, tarjeta):
    """Cobra el carrito y guarda el pedido. Ya funciona, no la toques."""
    total = carrito.total()
    if total == 0:
        raise ValueError("El carrito está vacío")
    id_pago = pasarela.cobrar(total, tarjeta)
    return repo.guardar(total, id_pago)


def finalizar_compra_con_cupon(carrito, pasarela, repo_pedidos, repo_cupones,
                               tarjeta, email):
    """Como finalizar_compra, pero controlando que cada cliente use cada
    cupón UNA sola vez.

    PASO 4 del reto.

    TODO 4.1
    1. Si el carrito tiene cupón y repo_cupones.esta_usado(carrito.cupon, email)
       es True, lanza CuponYaUsadoError ANTES de cobrar (¡no cobres nada!).
    2. Llama a finalizar_compra(carrito, pasarela, repo_pedidos, tarjeta)
       y guarda el id del pedido que devuelve.
    3. Si el carrito tenía cupón, márcalo como usado:
           repo_cupones.marcar_usado(carrito.cupon, email)
       Hazlo DESPUÉS de cobrar: si el cobro falla, el cupón no debe gastarse.
    4. Devuelve el id del pedido.

    Ejemplo:
        carrito con 120 € y cupón BIENVENIDA10
        -> se cobran 108.0 €, se guarda el pedido y el cupón queda usado
           para ese email. Una segunda compra con el mismo cupón y el mismo
           email lanza CuponYaUsadoError.

    Sus tests los escribes en tests/unit/test_checkout_cupones.py (con Mock)
    y en tests/integration/test_compra_con_cupon.py (con SQLite real).
    """
    if carrito.cupon is not None and repo_cupones.esta_usado(carrito.cupon, email):
        raise CuponYaUsadoError(f"{email} ya ha usado el cupón {carrito.cupon}")
    id_pedido = finalizar_compra(carrito, pasarela, repo_pedidos, tarjeta)
    if carrito.cupon is not None:
        repo_cupones.marcar_usado(carrito.cupon, email)
    return id_pedido

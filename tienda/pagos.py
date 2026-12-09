class PasarelaPago:
    def cobrar(self, importe: float, tarjeta: str) -> str:
        raise RuntimeError("Llamada real a la pasarela: no usar en tests")

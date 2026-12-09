import sqlite3


class RepositorioCupones:
    """Guarda en SQLite qué cliente (email) ha usado qué cupón.

    PASO 3 del reto. Aquí implementas:
        - TODO 3.1  marcar_usado
        - TODO 3.2  esta_usado
        - BONUS B.4 contar_usos

    El constructor y cerrar() ya están hechos: la tabla se crea sola.
    Sus tests (de integración) los escribes en
    tests/integration/test_repositorio_cupones.py.

    Para inspirarte, mira tienda/repositorio.py: es la misma idea.
    """

    def __init__(self, ruta):
        self.conn = sqlite3.connect(ruta)
        # La clave primaria (codigo, email) impide guardar dos veces
        # el mismo cupón para el mismo cliente.
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS cupones_usados "
            "(codigo TEXT, email TEXT, PRIMARY KEY (codigo, email))")

    def cerrar(self):
        self.conn.close()

    def marcar_usado(self, codigo, email):
        """Registra que `email` ha usado el cupón `codigo`.

        TODO 3.1
        Ejecuta un INSERT y haz commit (si no, el dato no se guarda):

            self.conn.execute(
                "INSERT INTO cupones_usados (codigo, email) VALUES (?, ?)",
                (codigo, email))
            self.conn.commit()

        Si se marca dos veces el mismo (codigo, email), SQLite lanzará
        sqlite3.IntegrityError. Es lo que queremos: no hace falta capturarlo.
        """
        self.conn.execute(
            "INSERT INTO cupones_usados (codigo, email) VALUES (?, ?)",
            (codigo, email))
        self.conn.commit()

    def esta_usado(self, codigo, email):
        """Devuelve True si `email` ya usó el cupón `codigo`, si no False.

        TODO 3.2
        Haz un SELECT y comprueba si devuelve alguna fila:

            fila = self.conn.execute(
                "SELECT 1 FROM cupones_usados WHERE codigo = ? AND email = ?",
                (codigo, email)).fetchone()

        fetchone() devuelve None si no hay ninguna fila.
        """
        fila = self.conn.execute(
            "SELECT 1 FROM cupones_usados WHERE codigo = ? AND email = ?",
            (codigo, email)).fetchone()
        return fila is not None

    def contar_usos(self, codigo):
        """BONUS B.4: cuántos clientes distintos han usado el cupón.

        Pista: "SELECT COUNT(*) FROM cupones_usados WHERE codigo = ?"
        y quédate con el primer elemento de fetchone().
        """
        return self.conn.execute(
            "SELECT COUNT(*) FROM cupones_usados WHERE codigo = ?",
            (codigo,)).fetchone()[0]

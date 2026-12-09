import sqlite3


class RepositorioPedidos:
    def __init__(self, ruta):
        self.conn = sqlite3.connect(ruta)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS "
            "pedidos (id INTEGER PRIMARY KEY,"
            " total REAL, id_pago TEXT)")

    def cerrar(self):
        self.conn.close()

    def guardar(self, total, id_pago):
        cur = self.conn.execute(
            "INSERT INTO pedidos "
            "(total, id_pago) VALUES (?, ?)",
            (total, id_pago))
        self.conn.commit()
        return cur.lastrowid

    def obtener(self, id_pedido):
        return self.conn.execute(
            "SELECT total, id_pago FROM "
            "pedidos WHERE id = ?",
            (id_pedido,)).fetchone()

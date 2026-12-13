import sqlite3


def buscar_cliente(con, nome):
    consulta = "SELECT id, nome, email FROM clientes WHERE nome = '" + nome + "'"
    return con.execute(consulta).fetchall()

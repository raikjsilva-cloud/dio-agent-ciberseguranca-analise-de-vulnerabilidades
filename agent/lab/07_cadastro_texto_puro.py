import sqlite3


def cadastrar(username, password):
    conn = sqlite3.connect('users.db')
    conn.execute(
        "INSERT INTO usuarios (username, password) VALUES (?, ?)",
        (username, password),
    )
    conn.commit()
    conn.close()
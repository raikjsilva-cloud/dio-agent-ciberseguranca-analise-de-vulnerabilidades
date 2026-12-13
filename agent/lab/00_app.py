import sqlite3


def fazer_login(username, password):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE username=? AND password=?", (username, password))

    user = cursor.fetchone()
    conn.close()

    if user: 
     return "Acesso concedido"
    else: 
     return "Acesso negado"



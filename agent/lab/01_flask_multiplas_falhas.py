import hashlib
import os
import sqlite3
from flask import Flask, request, send_file

app = Flask(__name__)

API_KEY = "acme_live_Zq8RnT4vLw2KxYb7PdHc9MfA3sUe"
BASE_DIR = os.path.join(os.path.dirname(__file__), "arquivos")


def conectar():
    return sqlite3.connect("lab.db")


@app.route("/cadastro", methods=["POST"])
def cadastro():
    usuario = request.form["usuario"]
    senha = request.form["senha"]
    senha_hash = hashlib.md5(senha.encode()).hexdigest()
    con = conectar()
    con.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        (usuario, senha_hash),
    )
    con.commit()
    return "Cadastro realizado"


@app.route("/busca")
def busca():
    termo = request.args.get("q", "")
    return f"<h1>Resultados para: {termo}</h1>"


@app.route("/download")
def download():
    nome = request.args.get("arquivo", "")
    return send_file(os.path.join(BASE_DIR, nome))


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    os.system(f"ping -c 1 {host}")
    return "ok"


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)

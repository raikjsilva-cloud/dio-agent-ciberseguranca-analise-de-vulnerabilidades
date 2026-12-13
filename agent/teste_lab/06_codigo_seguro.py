import hashlib
import hmac
import ipaddress
import os
import secrets
import subprocess

BASE_DIR = os.path.realpath(os.path.join(os.path.dirname(__file__), "arquivos"))
ITERACOES = 600_000


def criar_usuario(con, usuario, senha):
    salt = secrets.token_bytes(16)
    hash_senha = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)
    con.execute(
        "INSERT INTO usuarios (usuario, salt, hash) VALUES (?, ?, ?)",
        (usuario, salt, hash_senha),
    )
    con.commit()


def login(con, usuario, senha):
    linha = con.execute(
        "SELECT salt, hash FROM usuarios WHERE usuario = ?", (usuario,)
    ).fetchone()
    if linha is None:
        return False
    salt, hash_salvo = linha
    calculado = hashlib.pbkdf2_hmac("sha256", senha.encode(), salt, ITERACOES)
    return hmac.compare_digest(calculado, hash_salvo)


def caminho_seguro(nome):
    caminho = os.path.realpath(os.path.join(BASE_DIR, nome))
    if os.path.commonpath([BASE_DIR, caminho]) != BASE_DIR:
        raise ValueError("Caminho fora da pasta permitida")
    return caminho


def ping(host):
    ipaddress.ip_address(host)  # aceita apenas enderecos IP validos
    return subprocess.run(
        ["ping", "-c", "1", host], capture_output=True, text=True, timeout=5
    )

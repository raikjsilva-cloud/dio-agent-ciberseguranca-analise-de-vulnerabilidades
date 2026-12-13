import os

CHAVE_PAGAMENTO = "acme_live_Hk7Vn2QwRt9LzXc4MbY8PdJf6SgA"
DATABASE_URL = "postgresql://admin:Xk9#mP2vLq@db-prod-01.internal:5432/clientes"
SENHA_ADMIN = "Adm1n#2024"
SENHA_BANCO = os.getenv("DB_PASSWORD")
TOKEN_NARN = "changeme"
API_KEY = "AHAEFLspo_czxklhsayd8_iqwerpo2_8dasXaskDd"


def configuracao():
    return {
        "pagamento": CHAVE_PAGAMENTO,
        "banco": DATABASE_URL,
        "admin": SENHA_ADMIN,
        "token": TOKEN_NARN,
        "api": API_KEY,
    }
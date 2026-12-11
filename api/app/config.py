# Conexão com o banco de dados: a senha vem de um arquivo (segredo) ou da variável
import os

BANCO_HOST = os.environ.get("IPE_BANCO_HOST", "banco")
BANCO_NOME = os.environ.get("IPE_BANCO_NOME", "ipe")
BANCO_USUARIO = os.environ.get("IPE_BANCO_USUARIO", "postgres")


def ler_senha():
    arquivo = os.environ.get("IPE_BANCO_SENHA_FILE")
    if arquivo:
        with open(arquivo, encoding="utf-8") as f:
            return f.read().strip()
    return os.environ["IPE_BANCO_SENHA"]


BANCO_SENHA = ler_senha()

# Conexão com o banco de dados: tudo vem das variáveis de ambiente
import os

BANCO_HOST = os.environ.get("IPE_BANCO_HOST", "banco")
BANCO_NOME = os.environ.get("IPE_BANCO_NOME", "ipe")
BANCO_USUARIO = os.environ.get("IPE_BANCO_USUARIO", "postgres")
BANCO_SENHA = os.environ["IPE_BANCO_SENHA"]

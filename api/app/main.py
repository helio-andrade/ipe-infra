"""API de clientes da Contabilidade Ipê."""
import logging

import psycopg
from fastapi import FastAPI, HTTPException, Request
from psycopg.rows import dict_row
from pydantic import BaseModel, Field

from app import config

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("ipe")

app = FastAPI(title="API de clientes da Contabilidade Ipê", version="1.4")


def conectar():
    return psycopg.connect(host=config.BANCO_HOST, dbname=config.BANCO_NOME,
                           user=config.BANCO_USUARIO,
                           password=config.BANCO_SENHA,
                           row_factory=dict_row, connect_timeout=3)


class ClienteNovo(BaseModel):
    nome: str = Field(min_length=3, max_length=80)
    cidade: str = Field(min_length=2, max_length=60)
    telefone: str | None = Field(default=None, max_length=20)


@app.get("/clientes")
def listar(request: Request):
    with conectar() as con:
        clientes = con.execute(
            "SELECT id, nome, cidade, telefone FROM clientes ORDER BY id"
        ).fetchall()
    return {"clientes": clientes, "links": {"self": str(request.url)}}


@app.get("/clientes/{id}")
def obter(id: int):
    with conectar() as con:
        cliente = con.execute(
            "SELECT id, nome, cidade, telefone FROM clientes WHERE id = %s",
            (id,)).fetchone()
    if cliente is None:
        raise HTTPException(404, f"Cliente não encontrado: id {id}.")
    return cliente


@app.post("/clientes", status_code=201)
def incluir(dados: ClienteNovo, request: Request):
    with conectar() as con:
        cliente = con.execute(
            "INSERT INTO clientes (nome, cidade, telefone) VALUES (%s, %s, %s)"
            " RETURNING id, nome, cidade, telefone",
            (dados.nome, dados.cidade, dados.telefone)).fetchone()
    log.info("cliente %s incluído por %s", cliente["id"], request.client.host)
    return cliente


@app.get("/saude")
def saude():
    with conectar() as con:
        con.execute("SELECT 1")
    return {"status": "ok"}

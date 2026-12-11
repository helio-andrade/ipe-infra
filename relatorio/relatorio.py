"""Relatório mensal da Ipê (simulação): gera os lançamentos do mês e soma os de cada cliente.
Roda um processo por CPU, cada um com a sua parte dos lançamentos na memória."""
import os, random, time
from concurrent.futures import ProcessPoolExecutor

LANCAMENTOS = int(os.environ.get("LANCAMENTOS", "12000000"))     # por processo


def parte(semente):
    random.seed(semente)
    dados = [(random.randrange(1, 40), random.random() * 1000) for _ in range(LANCAMENTOS)]
    dados.sort()
    soma = {}
    for cliente, valor in dados:
        soma[cliente] = soma.get(cliente, 0) + valor
    return soma


if __name__ == "__main__":
    inicio = time.time()
    n = os.cpu_count()
    with ProcessPoolExecutor(n) as ex:
        partes = list(ex.map(parte, range(n)))
    total = {}
    for s in partes:
        for c, v in s.items():
            total[c] = total.get(c, 0) + v
    lanc = f"{n * LANCAMENTOS:_}".replace("_", ".")
    print(f"relatório pronto: {len(total)} clientes, {lanc} lançamentos, {time.time() - inicio:.0f} s")

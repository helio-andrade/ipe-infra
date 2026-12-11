# ipe-infra

Esta é a pasta de projeto da Contabilidade Ipê, a empresa fictícia da trilha [Docker do zero: contêineres no dia a dia](https://cod3x.net/c/22560/), do cod3x.net. A pasta nasce na aula 11, com o primeiro Dockerfile da API de clientes. Ela cresce até a aula 21, quando toda a stack migra para o servidor novo.

Cada aula tem uma tag com o estado da pasta no fim daquela aula. Para começar uma aula com tudo pronto, pegue a tag da aula anterior:

```
git clone https://github.com/helio-andrade/ipe-infra.git
cd ipe-infra
git checkout aula-15
```

| Tag | Aula | O que muda na pasta |
|---|---|---|
| `aula-11` | [Dockerfile do zero: a API da Ipê](https://cod3x.net/c/22560/a/22651/) | `api/` com a API (FastAPI e psycopg) e o primeiro Dockerfile |
| `aula-12` | [Imagens menores e mais seguras](https://cod3x.net/c/22560/a/22653/) | Dockerfile em dois estágios, usuário 10001 e `.dockerignore` |
| `aula-13` | [A aplicação pronta para contêiner](https://cod3x.net/c/22560/a/22655/) | configuração por ambiente, log na saída padrão, `HEALTHCHECK` e `api.env` |
| `aula-14` | [Tudo com um comando: a stack da Ipê](https://cod3x.net/c/22560/a/22699/) | `compose.yaml`, `.env` e `proxy/Caddyfile`; o `api.env` sai |
| `aula-15` | [Compose em dois ambientes](https://cod3x.net/c/22560/a/22701/) | `compose.prod.yaml`, homologação (`compose.homolog.yaml` e `.env.homolog`) e API 1.3, que lê a senha de um segredo |
| `aula-16` | [Atualizar e voltar versão](https://cod3x.net/c/22560/a/22718/) | API 1.4 (coluna `telefone`) e `confere.sh` |
| `aula-17` | [Logs e o disco que encheu](https://cod3x.net/c/22560/a/22720/) | nada: a rotação de logs fica em `/etc/docker/daemon.json` |
| `aula-18` | [Diagnóstico: o contêiner que não para de pé](https://cod3x.net/c/22560/a/22722/) | nada: o `mem_limit: 40m` entra e sai na mesma aula |
| `aula-19` | [Recursos e monitoramento](https://cod3x.net/c/22560/a/22724/) | `compose.operacao.yaml` (relatório, Uptime Kuma, Mailpit e Portainer), `relatorio/` e o Caddyfile com os nomes novos |
| `aula-20` | [Segurança no dia a dia](https://cod3x.net/c/22560/a/22835/) | banco publicado só em 127.0.0.1 e relatório rodando como `nobody` |
| `aula-21` | [Migração para o servidor novo](https://cod3x.net/c/22560/a/22837/) | `sistema/` (daemon.json, cron e script de backup) e `.gitignore` |

As aulas 1 a 10 não têm tag porque ainda não usam uma pasta de projeto. Os contêineres sobem com `docker run`, e os arquivos ficam em `/srv/ipe`, no servidor.

## O que não está aqui

- **`segredos/`**: as senhas do banco de produção e da homologação. Gere as suas como nas aulas 15 e 21, com `openssl rand -base64 24 > segredos/prod-banco-senha.txt`. O arquivo precisa do dono 10001 e do modo 600.
- **Dados:** o site (`/srv/ipe/site`), os volumes do banco, do Caddy e do Uptime Kuma, e os backups em `/srv/backup/ipe`.

Algumas tags trazem a senha do banco em texto:

- nas tags `aula-11` e `aula-12`, ela fica no `api/app/config.py` (`ipe-lab-2026`);
- na `aula-13`, no `api.env` (`ipe-nova-2026`);
- na `aula-14`, no `.env` (`ipe-nova-2026`).

São as senhas do laboratório, as mesmas que aparecem nas aulas; não as use fora dele. A aula 13 mostra por que a senha sai do código, e a aula 15, por que ela sai do `.env`.

Na aula 21, você cria o próprio repositório Git dentro da pasta. Se partiu de um clone deste, o repositório já existe; pule o `git init` e faça só o commit.

## Ambiente

Este é o laboratório das aulas:

- duas VMs Ubuntu Server 26.04 com Docker 29 e Compose 5;
- os nomes `ipe.lab`, `api.ipe.lab`, `status.ipe.lab`, `correio.ipe.lab` e `painel.ipe.lab` no arquivo hosts;
- o certificado da autoridade local do Caddy instalado na máquina que acessa os sites.

## Licença

MIT.

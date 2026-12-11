#!/bin/sh
# Confere a stack da Ipê depois de uma mudança: cada endereço precisa responder 200.
falhas=0
for url in https://ipe.lab/ https://api.ipe.lab/saude https://api.ipe.lab/clientes https://api.ipe.lab/clientes/1; do
    codigo=$(curl -s -o /dev/null -w '%{http_code}' --max-time 5 "$url")
    echo "$codigo  $url"
    [ "$codigo" = 200 ] || falhas=$((falhas + 1))
done
versao=$(curl -s --max-time 5 https://api.ipe.lab/openapi.json | jq -r .info.version)
echo "API na versão $versao"
if [ "$falhas" -gt 0 ]; then echo "ATENÇÃO: $falhas endereço(s) com problema"; exit 1; fi
echo "tudo certo"

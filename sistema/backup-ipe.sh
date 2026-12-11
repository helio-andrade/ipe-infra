#!/bin/sh
# Backup diário do banco da Ipê: dump lógico conferido, com 7 dias de retenção.
set -eu
DESTINO=/srv/backup/ipe
ARQUIVO="$DESTINO/ipe-$(date +%F-%H%M).dump"
BANCO="docker compose --project-directory /home/aluno/ipe-infra exec -T banco"
$BANCO pg_dump -U postgres -d ipe -Fc > "$ARQUIVO"
$BANCO pg_restore --list < "$ARQUIVO" > /dev/null
find "$DESTINO" -name 'ipe-*.dump' -mtime +7 -delete
echo "$(date '+%F %T') backup conferido: $ARQUIVO ($(du -h "$ARQUIVO" | cut -f1))"

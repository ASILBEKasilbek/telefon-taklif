#!/bin/bash
set -euo pipefail

BACKUP_DIR="${BACKUP_DIR:-/var/backups/telefon_taklif}"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
FILENAME="telefon_taklif_${TIMESTAMP}.sql.gz"

mkdir -p "$BACKUP_DIR"

pg_dump -h "${POSTGRES_HOST}" -U "${POSTGRES_USER}" -d "${POSTGRES_DB}" | gzip > "${BACKUP_DIR}/${FILENAME}"

find "$BACKUP_DIR" -name "*.sql.gz" -mtime +14 -delete

echo "Backup saved: ${BACKUP_DIR}/${FILENAME}"

#!/bin/bash
set -euo pipefail

APP_DIR="/opt/telefon_taklif"
VENV="$APP_DIR/venv"
GUNICORN_SOCK="/run/gunicorn/telefon_taklif.sock"

cd "$APP_DIR"
source "$VENV/bin/activate"

export DJANGO_SETTINGS_MODULE=config.settings.production

python manage.py migrate --noinput
python manage.py collectstatic --noinput

mkdir -p /run/gunicorn
chown www-data:www-data /run/gunicorn

exec gunicorn config.wsgi:application \
    --config docker/gunicorn/gunicorn.prod.conf.py \
    --daemon

echo "Gunicorn started"

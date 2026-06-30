import logging
import subprocess
from datetime import datetime
from pathlib import Path

from celery import shared_task
from django.conf import settings

logger = logging.getLogger(__name__)


@shared_task
def backup_database() -> str:
    backup_dir = Path(settings.BACKUP_DIR)
    backup_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = backup_dir / f"telefon_taklif_{timestamp}.sql"

    db = settings.DATABASES["default"]
    cmd = [
        "pg_dump",
        "-h", db["HOST"],
        "-p", str(db["PORT"]),
        "-U", db["USER"],
        "-d", db["NAME"],
        "-f", str(filename),
    ]

    env = {"PGPASSWORD": db["PASSWORD"]}

    try:
        subprocess.run(cmd, env=env, check=True, capture_output=True)
        logger.info("Database backup created: %s", filename)
        return str(filename)
    except subprocess.CalledProcessError as exc:
        logger.error("Database backup failed: %s", exc.stderr.decode())
        raise

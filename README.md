# Telefon Taklif

AI-powered phone recommendation platform. Users describe their needs in natural language, and the system extracts intent, queries the phone database, and returns personalized recommendations.

## Stack

- Python 3.12, Django 5, Django REST Framework
- PostgreSQL + pgvector
- Redis, Celery, Celery Beat
- OpenAI / Gemini / Local LLM (Ollama)
- Docker, Nginx, Gunicorn
- JWT Authentication

## Architecture

```
├── config/              # Django settings, URLs, Celery
├── apps/
│   ├── core/            # Base repository, exceptions, responses
│   ├── accounts/        # User auth, JWT, profile
│   ├── phones/          # Phone catalog, search, recommendations
│   └── chat/            # AI chatbot, conversation memory
├── ai/
│   ├── prompts/         # LLM prompt templates
│   ├── providers/       # OpenAI, Gemini, Local LLM adapters
│   ├── agent.py         # Recommendation agent
│   └── intent_parser.py # Intent extraction
├── docker/              # Dockerfile, Nginx, Gunicorn configs
├── deploy/              # Production systemd, backup scripts
└── tests/               # Unit and integration tests
```

## Quick Start

```bash
cp .env.example .env
docker compose up --build -d
docker compose exec web python manage.py createsuperuser
docker compose exec web python manage.py seed_phones
```

API: http://localhost/api/docs/

## API Endpoints

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | `/api/v1/auth/register/` | No | Register |
| POST | `/api/v1/auth/login/` | No | Login (JWT) |
| POST | `/api/v1/auth/refresh/` | No | Refresh token |
| GET/PATCH | `/api/v1/auth/profile/` | Yes | User profile |
| GET | `/api/v1/phones/` | No | Phone list |
| GET | `/api/v1/phones/{id}/` | No | Phone detail |
| GET | `/api/v1/phones/search/` | No | Search phones |
| POST | `/api/v1/phones/recommend/` | Yes | Get recommendations |
| POST | `/api/v1/chat/` | Yes | Chat with AI agent |
| GET | `/api/v1/chat/conversations/` | Yes | Conversation list |
| GET | `/api/v1/chat/conversations/{id}/` | Yes | Conversation detail |
| GET | `/api/v1/chat/conversations/{id}/history/` | Yes | Message history |

## LLM Configuration

Set `LLM_PROVIDER` in `.env`:

- `openai` — requires `OPENAI_API_KEY`
- `gemini` — requires `GEMINI_API_KEY`
- `local` — uses Ollama at `LOCAL_LLM_URL`

If no API key is configured, the system falls back to rule-based intent parsing and local LLM.

## Development

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements/dev.txt
python manage.py migrate
python manage.py seed_phones
python manage.py runserver
```

Run tests:

```bash
pytest
```

## Production Deployment (Ubuntu)

1. Clone repo to `/opt/telefon_taklif`
2. Create virtualenv and install dependencies
3. Copy `.env.example` to `.env` and configure production values
4. Run migrations and collect static files
5. Configure Nginx with `docker/nginx/nginx.prod.conf`
6. Install systemd service from `deploy/telefon-taklif.service`
7. Set up SSL certificates in `docker/nginx/ssl/`
8. Schedule backups with `deploy/backup.sh`

## Services (Docker Compose)

| Service | Port | Description |
|---------|------|-------------|
| nginx | 80 | Reverse proxy |
| web | 8000 | Django + Gunicorn |
| db | 5432 | PostgreSQL + pgvector |
| redis | 6379 | Cache and Celery broker |
| celery | — | Background tasks |
| celery-beat | — | Scheduled tasks |

## License

MIT

# Django + PostgreSQL + Nginx in Docker

Homework for the "Docker" topic: a Django app with a PostgreSQL database behind an Nginx reverse proxy, run with Docker Compose.

## Services

| Service | Image | Role |
|---|---|---|
| `web` | built from `Dockerfile` (Python 3.13) | Django app on port 8000 (network alias `django`) |
| `db` | `postgres:17-alpine` | PostgreSQL database, data in the `postgres_data` volume |
| `nginx` | `nginx:stable-alpine` | Listens on port 80 and proxies to `django:8000` |

## Run

```bash
docker compose up -d --build     # or: docker-compose up -d --build
```

Open http://localhost. The page shows the PostgreSQL version if the database connection works.

Optional: copy `.env.example` to `.env` to change the database credentials or the Django secret key.

## Useful commands

```bash
docker compose ps                                     # service status
docker compose logs -f web                            # Django logs
docker compose exec web python manage.py createsuperuser   # admin user for /admin/
docker compose down                                   # stop (add -v to delete the database)
```

## Structure

```
.
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── manage.py
├── config/          # Django project: settings (PostgreSQL), urls, wsgi
├── core/            # app with the home page view
└── nginx/
    └── nginx.conf
```

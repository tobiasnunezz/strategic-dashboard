# Strategic Dashboard

A clean, generic Django-based dashboard for tracking strategic objectives and key results. Demonstrates full-stack Python development with Docker deployment.

## Stack

- **Backend:** Python 3.12, Django 5.x
- **Database:** PostgreSQL 16
- **Frontend:** Bulma CSS, vanilla JS
- **Infra:** Docker, Docker Compose, Nginx
- **CI/CD:** GitHub Actions

## Features

- Objective & Key Result (OKR) tracking
- Progress logging with audit trail
- File evidence upload per key result
- Role-based access (viewer, editor, admin)
- PDF report export
- Dockerized deployment

## Quick Start

```bash
docker compose up -d --build
docker compose exec web python manage.py migrate
docker compose exec web python manage.py collectstatic --noinput
docker compose exec web python manage.py createsuperuser
```

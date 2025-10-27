# Restaurant Booking API (Django + MySQL)

This project demonstrates a Django backend that:

- Serves static HTML via Django views.
- Connects to **MySQL** (via Docker or local).
- Implements **Menu** and **Table Booking** APIs (CRUD).
- Provides **user registration & JWT authentication**.
- Includes **unit tests**.
- Ships with an **Insomnia** collection to test the API.

## Quickstart (Docker)

```bash
# 1) From project root:
docker compose up --build

# 2) Apply migrations (in a second terminal):
docker compose exec web python manage.py migrate

# 3) Create a superuser (optional for admin):
docker compose exec web python manage.py createsuperuser
```

The API will be available at: http://localhost:8000/api/

Docs (basic browsable DRF): http://localhost:8000/api/

Home page (static HTML served by Django): http://localhost:8000/

## Environment Variables

Copy `.env.example` to `.env` and adjust if running without Docker.

```
DJANGO_SECRET_KEY=change-me
DJANGO_DEBUG=1
DB_NAME=restaurant
DB_USER=restaurant
DB_PASSWORD=restaurant
DB_HOST=db
DB_PORT=3306
ALLOWED_HOSTS=*
```

## Endpoints

- `GET /` — Static HTML home page.
- `POST /api/auth/register/` — Create a user. Body: `{ "username": "", "password": "" }`
- `POST /api/auth/token/` — Obtain JWT. Body: `{ "username": "", "password": "" }`
- `POST /api/auth/token/refresh/` — Refresh JWT.

- `GET/POST /api/menu-items/`
- `GET/PUT/PATCH/DELETE /api/menu-items/{id}/`

- `GET/POST /api/bookings/` (auth required to create/update/delete)
- `GET/PUT/PATCH/DELETE /api/bookings/{id}/` (auth required)

## Run Locally (no Docker)

1. Create virtual env, install requirements.
2. Install MySQL and ensure a DB exists matching `.env` values.
3. `python manage.py migrate`
4. `python manage.py runserver 0.0.0.0:8000`

## Tests

```bash
# Docker
docker compose exec web python manage.py test

# Local
python manage.py test
```

## Insomnia

Open `insomnia_collection.json` in Insomnia and update host if needed.

# VYRO Workforce Intelligence Platform

VYRO is a modular workforce management and biometric attendance platform.
One Workforce. One Platform. Complete Visibility.

## Phase 1 foundation

- Django REST backend with custom users and role-based accounts
- Organization, branch, department, and workplace tenant models
- Employee records and organization isolation
- Attendance event ingestion with idempotent `event_id` handling
- Immutable audit-log entity
- JWT authentication and OpenAPI/Swagger documentation
- Responsive React management dashboard

## Run locally

### Backend

```bash
python3 -m venv .venv
.venv/bin/pip install -r backend/requirements.txt
cd backend
../.venv/bin/python manage.py migrate
../.venv/bin/python manage.py createsuperuser
../.venv/bin/python manage.py runserver
```

API: `http://127.0.0.1:8000/api/v1/`

Swagger: `http://127.0.0.1:8000/api/docs/`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Dashboard: `http://localhost:5173`

## Architecture notes

- Tenant isolation is enforced in API querysets using `request.user.organization_id`.
- Attendance events retain an original server-side receipt timestamp and a separate synchronization timestamp.
- Repeated event submissions return the existing record for idempotency.
- Biometric data is intentionally not stored in this foundation; device OS biometric APIs are the only supported verification layer and must return an authenticated account assertion.
- PostgreSQL, Redis, Celery, and external biometric integrations should replace SQLite/local development services before production deployment.

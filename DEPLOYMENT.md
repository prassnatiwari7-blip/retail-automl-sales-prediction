# Deployment Guide

This project is deployment-ready for a small academic/demo production environment using Flask + Waitress + SQLite.

## 1. Create Environment File

Copy `.env.example` to `.env`.

```powershell
Copy-Item .env.example .env
```

Edit `.env` and replace:

```text
SECRET_KEY=replace-with-a-long-random-secret-key
```

Use a long random value. Do not use the example value in production.

## 2. Install Dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## 3. Run Locally In Production Mode

```powershell
waitress-serve --listen=0.0.0.0:8000 wsgi:app
```

Open:

```text
http://127.0.0.1:8000
```

## 4. Deploy On Render/Railway-Style Platforms

Use these settings:

```text
Build command: pip install -r requirements.txt
Start command: waitress-serve --host=0.0.0.0 --port=$PORT wsgi:app
```

Environment variables:

```text
FLASK_ENV=production
SECRET_KEY=<your-long-random-secret-key>
MAX_CONTENT_LENGTH=33554432
MAX_DATASET_ROWS=100000
MAX_DATASET_COLUMNS=200
SESSION_COOKIE_SECURE=true
```

Set `SESSION_COOKIE_SECURE=true` only when the app is served over HTTPS.

## 5. Production Notes

- SQLite is suitable for a college project or single-user demo deployment.
- For many concurrent users, move experiment metadata to PostgreSQL and object storage.
- Uploaded datasets, trained models, generated plots, and reports are runtime files and are ignored by Git.
- `/health` returns a simple health-check response for deployment monitors.

## 6. Important Commands

Development:

```powershell
python app.py
```

Production:

```powershell
waitress-serve --listen=0.0.0.0:8000 wsgi:app
```

If the Waitress script is not on PATH:

```powershell
python -m waitress --listen=0.0.0.0:8000 wsgi:app
```

## 7. Docker Deployment

```powershell
docker build -t retail-automl .
docker run -p 8000:8000 --env-file .env retail-automl
```

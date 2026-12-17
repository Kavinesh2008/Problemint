# PROBLEMINT Deployment Guide

## Option 1: Unified Vercel Deployment (Current Production Setup)
- **URL:** `https://problemint.vercel.app`
- **Build Configuration (`vercel.json`):**
  - `@vercel/python` builds `app.py` (Python 3.12, `requirements.txt`: `Flask`, `Werkzeug`).
  - `@vercel/static` serves `index.html`, `css/*.css`, `js/*.js`.
  - Routes `/api/(.*)` and `/uploads/(.*)` to `/app.py`, static files via `filesystem`, and fallback to `/app.py`.
- **Environment Variables on Vercel:**
  - `SECRET_KEY` (configured)
  - `DEMO_MODE=true` (optional; defaults to `true`)
- **Caveat:** SQLite runs in `/tmp` on Vercel (`database.py`), so dynamic writes reset on cold starts and are not shared across concurrent serverless instances.

## Option 2: Separate Render Backend + Vercel Frontend
1. **Backend on Render:**
   - Use `render.yaml` (`runtime: python`, `buildCommand: pip install -r requirements.txt gunicorn`, `startCommand: gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --threads 4`, `healthCheckPath: /api/health`).
   - Set `SECRET_KEY` and `CORS_ALLOWED_ORIGINS=https://problemint.vercel.app`.
   - For permanent persistence across restarts, attach a persistent disk (`PROBLEMINT_DB_PATH=/var/data/database.db`) or migrate to managed Postgres.
2. **Frontend on Vercel:**
   - Set `window.PROBLEMINT_API_BASE = 'https://<your-render-service>.onrender.com/api'` before loading `js/api.js`.

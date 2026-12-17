# PROBLEMINT Production Readiness Checklist

## Verified Working Functionality
- [x] **Frontend:** Zero JS syntax errors (`node --check`), dark navy + electric-blue design system, responsive tables/sidebar, toast & modal UX, error recovery states, configurable API base (`window.PROBLEMINT_API_BASE` / `<meta name="api-base-url">`).
- [x] **Backend & Security:** Flask REST API, session cookies (`HttpOnly`, `SameSite=Lax`, `Secure` on serverless), Werkzeug password hashing, RBAC enforcement, parameterized SQLite queries, sensitive static path blocking (`404` for `.py`, `.db`, `.json`, `.env`, `.git`, `services/`), `/api/health` endpoint, mandatory production secret guard (`RENDER=1` / `PRODUCTION_STRICT=1`).
- [x] **AI Pipeline (Local Rule-Based + Fuzzy NLP):** Word-boundary keyword matching, `difflib` typo fallback, priority explanation (`priorityReason`), multi-issue splitting, and DB-validated department routing (`Electricity` -> `Electrical Maintenance` / `Maintenance Admin`).
- [x] **Database:** SQLite `WAL` mode, `busy_timeout=10000`, `foreign_keys=ON`, non-destructive `_ensure_db_ready()` startup.

## Render Backend Deployment Checklist
1. Create a Render Web Service from `Kavinesh2008/Problemint` using `render.yaml`:
   - **Build Command:** `pip install -r requirements.txt gunicorn`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --threads 4`
   - **Health Check Path:** `/api/health`
2. Set environment variables in Render Dashboard:
   - `SECRET_KEY` (generated strong secret)
   - `DEMO_MODE=true` (for evaluation) or `false` (for full dataset / clean production)
   - `CORS_ALLOWED_ORIGINS=https://problemint.vercel.app`
   - `PROBLEMINT_DB_PATH=/var/data/problemint.db` (if using a Render Persistent Disk on a paid plan; note Render `free` plan does not include persistent disks).

## Vercel Frontend Connection Checklist
1. Set `<meta name="api-base-url" content="https://<your-render-service>.onrender.com/api">` in `index.html` (or deploy unified Vercel with `vercel.json` for demo evaluation).
2. Ensure `CORS_ALLOWED_ORIGINS` on Render matches `https://problemint.vercel.app`.
3. Verify `GET https://<render-url>/api/health` returns `200 OK` before switching frontend traffic.

## Known Limitations & Rollback
- **Vercel `/tmp` SQLite:** Ephemeral across cold starts and not shared across concurrent serverless instances. Use Render persistent disk or migrate to managed Postgres for permanent multi-instance writes.
- **Demo Credentials:** Remove/disable `demoAccounts` in `js/app.js` and `/api/auth/google/demo` before real institutional rollout.
- **Rollback:** `git revert <commit>` on `main` or promote the previous `READY` deployment in Vercel Dashboard.

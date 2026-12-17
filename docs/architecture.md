# PROBLEMINT Architecture

## Overview
PROBLEMINT is an AI-assisted institutional complaint intelligence and prevention platform built with **Python 3 + Flask**, **SQLite 3**, and a **Vanilla HTML5/CSS3/JavaScript** Single-Page Application (SPA) with Chart.js.

## Components
- **Frontend (`index.html`, `css/styles.css`, `js/api.js`, `js/app.js`)**
  - Public landing page, 9-role institutional sign-in selector, registration, password reset, and demo account picker.
  - Hash-routed SPA (`#home`, `#staff-dashboard`, `#dashboard`, `#submit-problem`, `#my-complaints`, `#assigned-tasks`, `#incidents`, `#knowledge-base`, `#prevention-center`, `#analytics`, `#admin-users`, `#settings`, `#ai-assistant`).
  - Toast notifications, accessible confirmation/input modals, loading skeletons, and the **NEXUS AI** drawer.
- **Backend (`app.py`, `database.py`, `config.json`)**
  - REST API with session-cookie authentication (`HttpOnly`, `SameSite=Lax`, `Secure` on serverless), Werkzeug password hashing, role-based access control (`User`, `Department Admin`, `Organization Admin`), file uploads (`/api/upload`, `/uploads/<filename>`), and `/api/health`.
  - Serverless-aware SQLite initialization (`database.py`): uses system temp storage (`/tmp` on Vercel) and auto-seeds on cold start (`create_demo_database.py` when `DEMO_MODE=true`, `init_db.py` when `DEMO_MODE=false`).
- **Rule-Based AI & Routing Services (`services/`)**
  - `complaint_splitter.py`: Multi-issue clause segmentation while preserving causal/symptom clauses.
  - `categorization.py`: Word-boundary keyword scoring across 23+ categories with `difflib` fuzzy typo fallback.
  - `priority.py`: Critical/High/Low/Medium priority detection with human-readable reasons.
  - `routing.py`: Config-driven (`config.json`) and DB-validated department & officer assignment.
  - `escalation.py`: Automated SLA breach escalation chain.
- **Legacy / Reference Directory (`src/`, `pom.xml`, `Database/schema.sql`)**
  - Earlier Java prototype sources retained in the repository for reference; excluded from Vercel deployment via `.vercelignore`.

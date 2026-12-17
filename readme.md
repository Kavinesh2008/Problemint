<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,45:1D4ED8,100:6366F1&height=210&section=header&text=PROBLEMINT&fontSize=58&fontColor=FFFFFF&fontAlignY=38&desc=Campus%20Complaint%20Intelligence%20Platform&descAlignY=61&descSize=18" width="100%" alt="PROBLEMINT banner" />

### Every Problem Deserves a Solution.

An intelligent institutional platform to report campus problems, coordinate departments, track progress, and help prevent recurring issues.

<img src="https://readme-typing-svg.herokuapp.com?font=Inter&weight=600&size=17&duration=2800&pause=900&color=2563EB&center=true&vCenter=true&width=720&lines=Report+problems+in+plain+language.;Track+complaints+from+submission+to+resolution.;Bring+campus+teams+together+around+solutions." alt="Animated project tagline" />

[![Live Demo](https://img.shields.io/badge/LIVE%20DEMO-2563EB?style=for-the-badge&logo=vercel&logoColor=white)](https://problemint.vercel.app/)
[![Repository](https://img.shields.io/badge/GITHUB-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Kavinesh2008/Problemint)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-222222?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=111111)
![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=flat-square&logo=chartdotjs&logoColor=white)

</div>

---

## ✨ Overview

Campus issues can be difficult to report, route to the right team, and follow through to completion. **PROBLEMINT** brings these activities into one complaint-management workflow.

Users can describe an issue, provide its location and supporting photographs, and follow its progress. Staff can review reports, manage assigned work, and keep updates visible throughout the resolution process.

The platform is designed around four goals:

- **Accessible reporting** — describe a problem in natural language and attach photographic evidence.
- **Structured handling** — organise reports by category, location, priority, and responsible team.
- **Transparent tracking** — follow complaint status and view relevant updates.
- **Institutional insight** — use operational information to understand recurring issues and improve follow-up.

## 🖼️ Application Preview

### 1. Public landing page

The landing page introduces the platform and explains its report-to-resolution workflow.

<p align="center">
  <img src="docs/images/landing-page.webp" width="100%" alt="PROBLEMINT public landing page" />
</p>

### 2. Staff operations dashboard

A staff workspace with report summaries, active work, assigned tasks, completed items, recent reports, and notifications.

<p align="center">
  <img src="docs/images/staff-dashboard.webp" width="100%" alt="PROBLEMINT staff operations dashboard" />
</p>

### 3. Report a problem

The reporting flow supports category selection, campus location details, photographic evidence, and a plain-language problem description.

<p align="center">
  <img src="docs/images/report-submission.webp" width="100%" alt="PROBLEMINT complaint submission form" />
</p>

### 4. My complaints

Users can review submitted problems, see their current status, identify the assigned department, and open the complaint journey.

<p align="center">
  <img src="docs/images/my-complaints.webp" width="100%" alt="PROBLEMINT my complaints tracking page" />
</p>

---

## 🚀 Key Capabilities

| Capability | What it does |
|---|---|
| Complaint reporting | Captures problem descriptions, categories, locations, and photo evidence. |
| Complaint organisation | Structures reports for review and handling by the relevant teams. |
| Department workflow | Supports staff-facing dashboards and assigned complaint tasks. |
| Status tracking | Shows progress and updates for submitted complaints. |
| Notifications | Surfaces recent complaint-related updates. |
| Resolution verification | Allows users to review a reported solution and confirm whether it works. |
| Analytics | Provides institutional views of complaint activity and trends. |
| NEXUS AI interface | Provides an AI-assistant entry point within the application. |

## 🔄 How It Works

```mermaid
flowchart TD
    A[User reports a campus problem] --> B[Add category and location]
    B --> C[Attach photo evidence if available]
    C --> D[Submit complaint]
    D --> E[Review and department assignment]
    E --> F[Staff investigate and take action]
    F --> G[Solution is reported]
    G --> H[User verifies the outcome]
    H --> I[Complaint is completed or followed up]
```

## 🧱 Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, Flask |
| Database | SQLite |
| Charts and visualisation | Chart.js |
| Authentication utilities | Flask sessions, Werkzeug |
| API communication | REST endpoints, Fetch API |
| Deployment | Vercel (frontend), Render (backend) |

## 🏛️ System Architecture

```mermaid
flowchart LR
    U[Students and Staff] --> FE[Web Interface<br/>HTML · CSS · JavaScript]
    FE --> API[Flask Application<br/>REST API]
    API --> AUTH[Authentication<br/>and Access Control]
    API --> LOGIC[Complaint Workflow<br/>and Application Services]
    LOGIC --> DB[(SQLite Database)]
    API --> DASH[Dashboards<br/>and Analytics]
```

## 🧑‍💻 Getting Started

### Prerequisites

- Python 3.10 or later recommended
- pip
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Kavinesh2008/Problemint.git
cd Problemint
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a local `.env` file if the application uses environment-based configuration. Keep secret keys private and never commit `.env` to Git.

### 4. Initialise the database

Use the database initialisation command appropriate to your checkout and environment. For the standard development setup:

```bash
python init_db.py
```

### 5. Run the application

```bash
python app.py
```

Open the local address printed by Flask (commonly `http://127.0.0.1:5000`).

> **Note:** Demo data, environment variables, and database initialisation may differ between local and deployed environments. Refer to the project configuration before running setup commands on an existing database.

## 🗺️ Roadmap

Potential future improvements:

- [ ] More detailed complaint trend and department performance analytics
- [ ] Expanded multilingual reporting support
- [ ] Additional notification channels
- [ ] Stronger long-term managed database and file-storage configuration
- [ ] Enhanced recurring-issue and root-cause insights

## 👨‍💻 Author

**Kavinesh M**  
Computer Science and Engineering  
Sri Eshwar College of Engineering

[GitHub: @Kavinesh2008](https://github.com/Kavinesh2008)

---

<div align="center">

**PROBLEMINT — From reporting problems to coordinating solutions.**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366F1,55:1D4ED8,100:0F172A&height=110&section=footer" width="100%" alt="Footer banner" />

</div>

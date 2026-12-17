# ⚡ PROBLEMINT — Complaint Intelligence System

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:090E1A,50:312E81,100:2563EB&height=220&section=header&text=PROBLEMINT&fontSize=65&fontColor=FFFFFF&fontAlignY=38&desc=Turning%20Campus%20Problems%20Into%20Actionable%20Solutions&descAlignY=60&descSize=16" width="100%" />

<br/>

### Intelligent Campus Complaint Management, Tracking & Problem Prevention

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&weight=500&size=18&duration=3000&pause=900&color=60A5FA&center=true&vCenter=true&width=750&lines=Report+Smarter.+Resolve+Faster.;One+Complaint.+Multiple+Actionable+Issues.;From+Problem+Reporting+to+Institutional+Insights." alt="Animated typing text" />

<br/>

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org/)
[![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org/)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)](https://www.chartjs.org/)

<br/>

**A smarter approach to campus problem management.**

[Explore Features](#-key-features) · [Architecture](#-system-architecture) · [Installation](#-getting-started) · [Workflow](#-how-it-works)

</div>

---

## 🌌 About PROBLEMINT

Campus problems are often reported through disconnected channels, assigned to the wrong departments, or left without transparent follow-up.

**PROBLEMINT** is a Complaint Intelligence System designed to transform ordinary campus problem reports into structured, actionable, and independently trackable complaints.

Instead of simply collecting complaints, PROBLEMINT focuses on the complete complaint journey:

- Understand the reported problem.
- Identify multiple issues within a single description.
- Categorise and prioritise each issue.
- Route complaints to the appropriate department.
- Track acknowledgement and resolution.
- Identify recurring problems through institutional analytics.

> **Our vision:** Move beyond complaint registration towards intelligent, transparent, and accountable campus problem management.

---

## ✨ Key Features

<table>
<tr>
<td width="50%">

### 🧠 Multi-Issue Detection

Identify multiple independent problems from a single complaint and convert them into separately manageable issues.

</td>
<td width="50%">

### 🎯 Intelligent Categorisation

Process complaint descriptions across 39 configured institutional categories using rule-based intelligence.

</td>
</tr>
<tr>
<td>

### 🚦 Priority Detection

Classify complaints into Low, Medium, High, and Critical priority levels.

</td>
<td>

### 🏢 Smart Department Routing

Use configurable category-to-department mappings to direct complaints to responsible teams.

</td>
</tr>
<tr>
<td>

### 📍 Location Identification

Identify relevant campus location information from submitted complaint descriptions.

</td>
<td>

### ⏱️ SLA & Escalation Monitoring

Monitor acknowledgement and action deadlines and flag delayed complaints for further attention.

</td>
</tr>
<tr>
<td>

### 📊 Institutional Analytics

Explore complaint trends, category distribution, incidents, resolutions, and recurring problems.

</td>
<td>

### 🤖 NEXUS AI Assistant

An assistant interface designed to support complaint workflows and access to relevant institutional intelligence.

</td>
</tr>
</table>

---

## 🖥️ Application Showcase

The following sections are intended for screenshots captured from the actual application.

<div align="center">

### 01 — Application Landing Page

<img src="docs/images/landing-page.png" width="95%" alt="PROBLEMINT landing page"/>

### 02 — User Dashboard

<img src="docs/images/dashboard.png" width="95%" alt="PROBLEMINT dashboard"/>

### 03 — Complaint Submission & Tracking

<img src="docs/images/complaint-tracking.png" width="95%" alt="Complaint tracking interface"/>

### 04 — Institutional Analytics

<img src="docs/images/analytics.png" width="95%" alt="Analytics dashboard"/>

</div>

> 📸 Replace these image paths with screenshots from your running application. Create the `docs/images/` folder and add the corresponding images.

---

## 🔍 Intelligent Multi-Issue Processing

One of PROBLEMINT's central ideas is that a single complaint may contain multiple unrelated problems.

### Example input

> "The hostel food quality is poor, the water cooler near Block B is not working, Wi-Fi is slow, the washroom is dirty and the lift is not working."

### How PROBLEMINT structures the report

| Identified issue | Category | Responsible department |
|---|---|---|
| Poor hostel food | Hostel Food | Mess / Food Administration |
| Water cooler malfunction | Water Supply | Water & Maintenance |
| Slow Wi-Fi | Internet / Wi-Fi | Network Administration |
| Dirty washroom | Sanitization | Housekeeping |
| Lift malfunction | Lift / Elevator | Lift Maintenance |

**Result:** One complex report becomes five independently manageable issues.

---

## 🔄 Complaint Lifecycle

PROBLEMINT is designed around a transparent complaint journey, allowing users and authorised departments to follow the progress of reported problems.

```mermaid
flowchart TD
    A["📝 Complaint Submitted"] --> B["🧠 Automated Analysis"]
    B --> C["🔍 Multi-Issue Detection"]
    C --> D["🏷️ Categorisation"]
    D --> E["🚦 Priority Detection"]
    E --> F["📍 Location Identification"]
    F --> G["🏢 Department Routing"]
    G --> H["👁️ Department Acknowledgement"]
    H --> I["🛠️ Action Started"]
    I --> J["✅ Resolution"]
    J --> K["🔄 User Verification"]
    K --> L["📊 Institutional Insights"]

    classDef start fill:#172554,stroke:#3B82F6,color:#fff
    classDef process fill:#312E81,stroke:#818CF8,color:#fff
    classDef finish fill:#064E3B,stroke:#34D399,color:#fff

    class A start
    class B,C,D,E,F,G,H,I process
    class J,K,L finish
```

### Lifecycle stages

`Submitted → AI Categorised → Forwarded → Seen → Accepted → Action Started → Resolved → Closed / Reopened`

---

## 👥 User Roles & Access Management

The application supports nine institutional roles with role-based access.

| Role | Responsibility |
|---|---|
| 🎓 Student | Submit and track personal complaints |
| 👨‍🏫 Teaching Staff | Report campus issues and access permitted staff features |
| 🧑‍💼 Non-Teaching Staff | Report and manage authorised operational issues |
| 🔬 Research Staff | Report research-related and campus issues |
| 🧪 Lab Technician | Handle authorised laboratory-related issues |
| 🔧 Maintenance Worker | Manage assigned maintenance tasks |
| 🧹 Housekeeping Staff | Manage assigned housekeeping tasks |
| 🏢 Department Admin | Manage department complaints and assignments |
| 🛡️ Institutional Admin | Oversee institution-wide operations and users |

Each role receives access according to its authorised responsibilities and data permissions.

---

## 🏗️ System Architecture

PROBLEMINT follows a modular Flask-based architecture that separates the user interface, application logic, complaint intelligence services, and database operations.

```mermaid
flowchart TB
    U["👤 Users & Administrators"]
    UI["🌐 HTML5 + CSS3 + JavaScript"]
    API["⚙️ Flask Application & REST APIs"]
    AUTH["🔐 Authentication & RBAC"]
    SERVICES["🧠 Complaint Intelligence Services"]
    DB[("🗄️ SQLite Database")]
    ANALYTICS["📊 Department Workspace & Analytics"]

    U --> UI
    UI --> API
    API --> AUTH
    AUTH --> SERVICES
    SERVICES --> DB
    DB --> ANALYTICS

    classDef frontend fill:#1E3A8A,stroke:#60A5FA,color:#fff
    classDef backend fill:#312E81,stroke:#A78BFA,color:#fff
    classDef storage fill:#064E3B,stroke:#34D399,color:#fff

    class UI frontend
    class API,AUTH,SERVICES backend
    class DB,ANALYTICS storage
```

### Intelligence Services

| Module | Purpose |
|---|---|
| `categorization.py` | Complaint categorisation |
| `complaint_splitter.py` | Multi-issue separation |
| `priority.py` | Priority detection |
| `routing.py` | Department routing |
| `escalation.py` | Escalation management |

---

## 🛠️ Technology Stack

<div align="center">

| Layer | Technologies |
|---|---|
| Frontend | HTML5 · CSS3 · JavaScript |
| Backend | Python · Flask |
| Database | SQLite 3 |
| Visualisation | Chart.js |
| Authentication | Flask sessions · Werkzeug |
| Communication | Fetch API · REST APIs |
| Version Control | Git · GitHub |

</div>

---

## ⚙️ Getting Started

Follow these steps to run PROBLEMINT locally.

### Prerequisites

- Python 3.x
- pip
- Git
- A modern web browser

### 1. Clone the repository

```bash
git clone https://github.com/Kavinesh2008/Problemint.git
```

### 2. Navigate to the project

```bash
cd Problemint
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialise the database

```bash
python init_db.py
```

### 5. Start the Flask application

```bash
python app.py
```

### 6. Open in your browser

```text
http://127.0.0.1:5000
```

---

## 💡 What Makes PROBLEMINT Different?

| Traditional complaint systems | PROBLEMINT approach |
|---|---|
| One report treated as one issue | Multiple issues can be separated |
| Manual categorisation | Automated rule-based categorisation |
| Unclear department assignment | Configurable department routing |
| Limited progress visibility | Complaint lifecycle tracking |
| Delayed follow-up | SLA and escalation monitoring |
| Reactive complaint handling | Recurring-problem insights |

### Core differentiators

1. Multi-issue complaint separation.
2. Automated categorisation and priority detection.
3. Location-aware department routing.
4. Department acknowledgement monitoring.
5. SLA-based escalation management.
6. Analytics for recurring-problem identification.

---

## 🚀 Future Roadmap

The following are proposed enhancements, not claims of completed functionality.

- [ ] Advanced language-model integration for ambiguous complaints.
- [ ] Improved root-cause analysis.
- [ ] Interactive campus complaint map.
- [ ] Email and SMS notifications.
- [ ] Persistent managed cloud database.
- [ ] Secure cloud file storage.
- [ ] Multi-campus institutional support.
- [ ] Advanced department performance analytics.
- [ ] Tamil and multilingual support.

---

## 🎯 Project Vision

PROBLEMINT aims to make campus problem management more transparent, structured, and accountable.

By combining complaint processing, issue separation, department workflows, acknowledgement monitoring, and institutional insights, the platform seeks to help educational institutions move from simply collecting complaints to understanding and preventing recurring problems.

---

## 👨‍💻 Development Team

<div align="center">

### Developed by

**Kavinesh M**

Department of Computer Science and Engineering  
Sri Eshwar College of Engineering

**Design Thinking & Innovation Project**

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-Kavinesh2008-181717?style=for-the-badge&logo=github)](https://github.com/Kavinesh2008)
[![Repository](https://img.shields.io/badge/Project-PROBLEMINT-2563EB?style=for-the-badge&logo=github)](https://github.com/Kavinesh2008/Problemint)

<br/>

*Building smarter systems for real-world problems.*

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2563EB,50:312E81,100:090E1A&height=120&section=footer" width="100%"/>

</div>

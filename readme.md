# Complaint Intelligence System
### Intelligent Campus Complaint Management, Tracking & Problem Prevention

A smart campus complaint management platform that transforms everyday problem reports into structured, actionable and trackable complaints through automated analysis, intelligent categorisation, department routing and transparent resolution tracking.

---

## 1. About the Project

Managing campus complaints can be challenging when problems are reported through different channels, assigned to the wrong departments or left without proper follow-up.

The **Complaint Intelligence System** provides a centralised platform where students and institutional staff can report problems, monitor progress and receive resolution updates.

The system analyses complaint descriptions, identifies individual issues, suggests relevant categories, detects priority and location, and routes complaints to the appropriate department.

Beyond handling individual complaints, the platform aims to help administrators identify recurring campus problems and improve institutional accountability.

## 2. Key Features

### 2.1 Intelligent Multi-Issue Detection
A single complaint can contain multiple unrelated problems. The system analyses the submitted description and separates distinct issues into independently manageable sub-tickets.

**Example:**

A user reports:

"The hostel food quality is poor, the water cooler near Block B is not working, Wi-Fi is slow, the washroom is dirty and the lift is not working."

The system is designed to identify five separate issues rather than treating the entire description as one complaint.

### 2.2 Automated Categorisation and Priority Detection
- Maps complaints across 39 configured institutional categories.
- Identifies the likely nature of the reported issue.
- Detects location information from complaint descriptions.
- Assigns a priority level: Low, Medium, High or Critical.
- Uses rule-based intelligence to process complaint information.

### 2.3 Department-Based Complaint Routing
Complaints are routed using configurable category-to-department mappings.

Example routing:

| Complaint | Responsible department |
|---|---|
| Hostel food quality | Mess / Food Administration |
| Water supply | Water & Maintenance |
| Internet connectivity | Network Administration |
| Washroom cleanliness | Housekeeping |
| Lift malfunction | Lift Maintenance |

### 2.4 Transparent Complaint Journey
Users can monitor the progress of their complaints through a lifecycle timeline.

**Complaint lifecycle:**

Submitted → AI Categorised → Forwarded → Seen → Accepted → Action Started → Resolved → Closed / Reopened

The timeline records relevant activity, including timestamps and responsible users, where supported by the implementation.

### 2.5 Department Acknowledgement Monitoring
The system tracks whether the assigned department has viewed and acknowledged a complaint.

It maintains:
- Seen status.
- Viewing timestamp.
- Responsible department user.
- Acknowledgement status.
- Complaint activity history.

### 2.6 SLA and Escalation Management
Complaints can be monitored against configured response deadlines.

When acknowledgement or action is delayed beyond the applicable SLA, the escalation mechanism can flag the complaint for further attention.

### 2.7 NEXUS AI — Intelligent Assistant
NEXUS AI is the platform's assistant interface.

It is intended to help users understand complaint workflows and support authorised users in accessing relevant complaint intelligence and analytics.

Its available capabilities depend on the configured backend integration.

### 2.8 Institutional Analytics and Problem Prevention
The platform includes administrative intelligence modules intended to support:
- Complaint analytics.
- Category distribution.
- Incident monitoring.
- Resolution history.
- Recurring-problem identification.
- Prevention recommendations.
- Department-level monitoring.

---

## 3. User Roles and Access Management

The application supports nine institutional roles with role-based access.

| Role | Primary responsibility |
|---|---|
| Student | Submit and track personal complaints |
| Teaching Staff | Report campus issues and access permitted staff features |
| Non-Teaching Staff | Report and manage authorised operational issues |
| Research Staff | Report research-related and campus issues |
| Lab Technician | Handle authorised laboratory-related issues |
| Maintenance Worker | Manage assigned maintenance tasks |
| Housekeeping Staff | Manage assigned housekeeping tasks |
| Department Admin | Manage department complaints, assignments and analytics |
| Institutional Admin | Oversee institution-wide operations and user management |

Each role receives access according to its authorised responsibilities and data permissions.

---

## 4. How the System Works

The complaint-processing workflow follows these stages:

1. **Problem Reporting:** A user submits a complaint through the campus portal.
2. **Input Analysis:** The system processes the complaint description.
3. **Issue Separation:** Multiple independent problems are separated into individual tickets when detected.
4. **Categorisation:** Each issue is mapped to a configured category.
5. **Priority Detection:** The system determines an appropriate priority level.
6. **Location Identification:** Relevant campus location information is extracted.
7. **Department Routing:** The issue is assigned to the responsible department or officer.
8. **Acknowledgement:** The assigned department views and acknowledges the complaint.
9. **Resolution:** The responsible team updates the complaint status.
10. **User Verification:** The reporting user can verify the resolution.
11. **Problem Insights:** Administrators can examine complaint trends and recurring issues.

---

## 5. System Architecture

The application follows a modular Flask-based architecture.

### Presentation Layer
- HTML5
- CSS3
- Vanilla JavaScript
- Chart.js
- Fetch API

### Application Layer
- Flask application and REST API endpoints.
- Authentication and session management.
- Role-based access control.
- Complaint lifecycle management.
- AI-assisted analysis services.
- Department routing.
- Escalation management.
- Analytics and NEXUS AI integration.

### Intelligence Services
- `categorization.py`
- `complaint_splitter.py`
- `priority.py`
- `routing.py`
- `escalation.py`

### Data Layer
- SQLite database.
- User and role information.
- Complaint records.
- Department assignments.
- Status history and notifications.

### Architecture Flow

User Interface
↓
Flask API and Authentication
↓
Complaint Processing Services
↓
Categorisation, Splitting, Priority and Routing
↓
SQLite Database
↓
Department Workspace and Administrative Analytics

---

## 6. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application and API framework |
| SQLite 3 | Database |
| HTML5 | Frontend structure |
| CSS3 | Styling and responsive layouts |
| JavaScript | Frontend interactions and API communication |
| Chart.js | Analytics visualisations |
| Werkzeug | Password hashing utilities |
| GitHub | Version control |

---

## 7. Installation and Setup

### Prerequisites

- Python 3.x
- pip
- Git
- A modern web browser

### Step 1: Clone the repository

```bash
git clone https://github.com/Kavinesh2008/Problemint.git
```

### Step 2: Navigate to the project directory

```bash
cd Problemint
```

### Step 3: Install dependencies

```bash
pip install flask
```

Install any additional dependencies listed in the project's requirements file, if available.

### Step 4: Initialise the database

```bash
python init_db.py
```

This prepares the SQLite database and initial demonstration data.

### Step 5: Start the application

```bash
python app.py
```

### Step 6: Open the application

```text
http://127.0.0.1:5000
```

---

## 8. Demonstration Scenario

### Multi-Issue Complaint Processing

**Sample complaint:**

"The hostel food quality is poor, the water cooler near Block B is not working, Wi-Fi is slow, the washroom is dirty and the lift is not working."

The system is designed to process the description into the following independent issues:

| Issue | Category | Assigned department |
|---|---|---|
| Poor hostel food | Hostel Food | Mess / Food Administration |
| Water cooler malfunction | Water Supply | Water & Maintenance |
| Slow Wi-Fi | Internet / Wi-Fi | Network Administration |
| Dirty washroom | Sanitization | Housekeeping |
| Lift malfunction | Lift / Elevator | Lift Maintenance |

Each resulting ticket can be tracked independently through its assigned department and complaint lifecycle.

This demonstrates the project's central idea: **one complex report can become multiple actionable and independently trackable issues.**

---

## 9. Project Novelty

The project's main contribution is the integration of multiple complaint-intelligence capabilities into a single institutional workflow.

**Key differentiators:**

1. Multi-issue complaint separation instead of treating every submission as one issue.
2. Automated categorisation and context-based priority detection.
3. Location-aware department routing.
4. Transparent complaint viewing and acknowledgement telemetry.
5. SLA-based escalation monitoring.
6. Recurring-problem analysis to support preventive institutional action.

Rather than focusing only on complaint registration, the system aims to support the complete journey from reporting to resolution and institutional learning.

---

## 10. Future Enhancements

The following enhancements are proposed for future development:

- **LLM Integration:** Use an external or locally hosted language model to improve understanding of ambiguous complaint descriptions.
- **Advanced Complaint Intelligence:** Improve categorisation, issue separation and root-cause analysis using validated data.
- **Interactive Campus Map:** Visualise complaint locations and recurring problem areas.
- **Email and SMS Alerts:** Notify users and administrators about updates and SLA breaches.
- **Persistent Cloud Database:** Migrate to managed PostgreSQL for reliable production persistence.
- **Secure Cloud File Storage:** Store complaint photographs and evidence using persistent object storage.
- **Institutional Multi-Tenancy:** Support multiple campuses with configurable departments and routing rules.
- **Advanced Analytics:** Provide detailed institutional reports and department performance insights.
- **Multilingual Support:** Introduce Tamil and other language options.

---

## 11. Project Vision

The vision of the Complaint Intelligence System is to make campus complaint management more transparent, organised and accountable.

By combining structured complaint processing, automated analysis, department-level workflows and recurring-problem insights, the platform aims to help educational institutions move beyond simple complaint registration towards smarter campus problem management.

---

**Developed as a Design Thinking & Innovation Project**

Department of Computer Science and Engineering  
Sri Eshwar College of Engineering

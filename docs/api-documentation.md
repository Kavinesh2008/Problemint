# PROBLEMINT API Documentation

Base URL: `/api` (or `window.PROBLEMINT_API_BASE` when frontend and backend are hosted separately).

| Endpoint | Method(s) | Purpose | Auth | Role |
|---|---|---|---|---|
| `/api/health` | `GET` | Health & SQLite connectivity check | Public | Any |
| `/api/users` | `GET` | List public non-sensitive user profiles | Public | Any |
| `/api/check-auth` | `GET` | Check current session authentication | Public | Any |
| `/api/me` | `GET` | Get authenticated user profile | Required | Any |
| `/api/login` | `POST` | Authenticate with email/ID + password | Public | Any |
| `/api/logout` | `GET`, `POST` | Clear session cookie | Public | Any |
| `/api/register` | `POST` | Register new `User` account (8+ chars, letters+numbers) | Public | Any |
| `/api/forgot-password` | `POST` | Generate 6-digit password reset code | Public | Any |
| `/api/reset-password` | `POST` | Reset password with verification code | Public | Any |
| `/api/auth/google/*` | `GET`, `POST` | Google OAuth config/URL/callback/verify/demo | Public | Any |
| `/api/upload` | `POST` | Upload photo evidence (multipart or base64) | Required | Any |
| `/uploads/<filename>` | `GET` | Serve evidence to owner/assignee/admin | Required | Scoped |
| `/api/settings` | `GET`, `POST` | Read/save user profile & notification settings | Required | Any |
| `/api/settings/change-password` | `POST` | Change authenticated user's password | Required | Any |
| `/api/admin/users` | `GET`, `POST` | List/create institutional accounts | Required | `Organization Admin` |
| `/api/admin/users/<id>` | `PUT`, `DELETE` | Update or deactivate account | Required | `Organization Admin` |
| `/api/admin/users/<id>/reset-password` | `POST` | Reset account password | Required | `Organization Admin` |
| `/api/admin/users/bulk-import` | `POST` | Bulk import user accounts | Required | `Organization Admin` |
| `/api/dashboard/stats` | `GET` | Role-scoped stats, 7-day trend, categories, hotspots | Required | Any |
| `/api/analytics` | `GET` | Institution-wide analytics & resolution metrics | Required | `Organization Admin` |
| `/api/complaints/analyze` | `POST` | Multi-issue split, category, priority & routing preview | Public | Any |
| `/api/complaints/pre-troubleshoot` | `POST` | Safety hazard warnings, KB matches & checklist | Public | Any |
| `/api/complaints/self-service-resolved` | `POST` | Log self-service resolution | Required | Any |
| `/api/complaints/pre-resolution` | `POST` | Fetch prior solutions by category/location | Public | Any |
| `/api/complaints/similar` | `POST` | Find similar existing complaints | Public | Any |
| `/api/complaints` | `GET`, `POST` | List scoped complaints / create single or split tickets | Required | Scoped |
| `/api/complaints/<id>` | `GET` | Complaint details, timeline & attachments | Required | Scoped |
| `/api/complaints/<id>/acknowledge` | `POST` | Acknowledge complaint & stop SLA breach | Required | Assignee / Admin |
| `/api/complaints/<id>/update-status` | `POST` | Update status & append timeline entry | Required | Assignee / Admin |
| `/api/admin/escalation-check` | `GET`, `POST` | Audit SLA breaches & trigger escalations | Required | `Organization Admin` |
| `/api/admin/escalations` | `GET` | List escalated complaints | Required | `Organization Admin` |
| `/api/incidents` | `GET` | List clustered incidents | Required | `Department Admin` / `Organization Admin` |
| `/api/incidents/<id>` | `GET` | Incident detail, root cause hypothesis & provenance | Required | `Department Admin` / `Organization Admin` |
| `/api/resolutions` | `GET`, `POST` | List/record incident resolution attempts | Required | `Department Admin` / `Organization Admin` |
| `/api/verification` | `POST` | User verifies/reopens resolved complaint | Required | Owner / Admin |
| `/api/knowledge` | `GET` | Search organizational knowledge base | Required | `Organization Admin` |
| `/api/prevention` | `GET` | List prevention recommendations | Required | `Department Admin` / `Organization Admin` |
| `/api/prevention/<id>/action` | `POST` | Approve/reject/complete recommendation | Required | `Department Admin` / `Organization Admin` |
| `/api/copilot`, `/api/copilot/ask` | `POST` | Context-aware natural language assistant | Required | Scoped |
| `/api/notifications`, `/api/notifications/read` | `GET`, `POST` | Scoped notifications & persistent read state | Required | Scoped |

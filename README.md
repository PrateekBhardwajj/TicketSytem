🎟️ Helpdesk & Ticket Management System (Django + DRF + Celery)
🚀 Overview

This project is a Helpdesk & Ticket Management System built with Django, Django REST Framework, and Celery.
It allows users to raise tickets, agents to manage tickets, and admins to oversee the system.

Escalations are handled asynchronously with Celery + Redis, ensuring tickets that miss resolution timelines are automatically escalated with email alerts.

This assignment is built as part of the VarsityPro Internship Challenge (DeskOS).

⚙️ Features
🔑 Authentication & User Management

User registration & authentication (Django Auth + DRF auth).

Users can login, logout, update, and delete their account.

Roles:

User → Can raise/view own tickets.

Agent → Assigned tickets, can update/resolve them.

Admin → Full access (users, tickets, escalations).

🎟️ Ticket Management

Users:

Create tickets with: title, description, priority (low/medium/high), status.

View only their own tickets.

Agents:

View tickets assigned to them.

Update ticket status, add comments/updates.

Admins:

View all tickets.

Assign or reassign tickets to agents.

Delete tickets.

⏰ Escalation & Alerts (Celery)

Tickets auto-escalate if unresolved:

High priority → 1 hr

Medium priority → 4 hrs

Low priority → 24 hrs

On escalation:

Ticket status changes to "escalated".

Email alert sent to Admin + Ticket Creator (via console email backend).

Escalations run via Celery periodic tasks and never block API requests.

🔍 Search & Filtering

Search tickets by: title, status, priority, assigned_to.

Search users by keyword → returns field:

🛡️ Permissions & Security

Users → can only access their own tickets.

Agents → can only access assigned tickets.

Admins → full access.

DRF permissions applied to enforce strict role-based access.

📑 Documentation

Interactive API docs with Swagger/OpenAPI (drf-spectacular or drf-yasg).

Each endpoint includes request/response examples.

🏆 Bonus Features

Ticket comments → threaded updates per ticket.

Reporting endpoint → Number of tickets opened, resolved, escalated in the last 7 days.

📦 Tech Stack

Backend → Django 5.x + Django REST Framework

Task Queue → Celery

Broker → Redis

Database → SQLite (default) / PostgreSQL (recommended)

Email → Django console email backend

Python → 3.11+
🔧 Installation & Setup
1. Clone the repository
git clone https://github.com/your-username/helpdesk-system.git
cd helpdesk-system
2. Apply migrations
python manage.py migrate
3.Create superuser
python manage.py createsuperuser
4.Start Redis
Start Redis
5.Run Celery worker & beat (in separate terminals)
celery -A core worker -l info
celery -A core beat -l info
6.Start Django server
Start Django server

🔄 Example Workflow

User creates a High Priority ticket.

If unresolved for > 1 hr, Celery escalates it.

Ticket status auto-updates → "escalated".

Email alert sent to Admin + User.

📂 Project Structure
helpdesk-system/
│── core/              # Project settings
│── tickets/           # Ticket app (models, views, tasks)
│   ├── models.py      # Ticket + Comment models
│   ├── serializers.py # DRF serializers
│   ├── views.py       # API views
│   ├── tasks.py       # Celery escalation logic
│   ├── permissions.py # Role-based access control
│── accounts/             # User app (roles, auth, profile mgmt)
│── README.md
│── manage.py

📌 Example API Endpoints

POST /api/register/ → Register user

POST /api/login/ → Login

POST /api/tickets/ → Create ticket

GET /api/tickets/ → List user’s tickets

GET /api/tickets/assigned/ → List agent’s tickets

PATCH /api/tickets/{id}/ → Update ticket status

GET /api/reports/weekly/ → Weekly report



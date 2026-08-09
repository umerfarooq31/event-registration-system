# Event Registration System

A REST API for managing events and user registrations using **Django** and **Django REST Framework**.

The system provides user registration and token authentication, event management, event registration, capacity validation, duplicate registration prevention, and registration cancellation. Event management is restricted to staff/admin users.

---

## Project Overview

The Event Registration System is a backend API where:

- Users can create an account and login.
- Authenticated users can view available events.
- Users can register for events.
- Users can view and cancel their own registrations.
- Duplicate registrations are prevented.
- Users cannot register for past events.
- Event capacity is checked before registration.
- Staff/Admin users can create, update, and delete events.
- Events and registrations are managed using `ModelViewSet` and `DefaultRouter`.
- User registration is handled using `CreateAPIView`.
- API authentication is implemented using DRF Token Authentication.
- Automated API tests are included.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Programming Language |
| Django | Backend Framework |
| Django REST Framework | REST API |
| PostgreSQL | Database |
| DRF Token Authentication | Authentication |

---

## Project Structure

```text
event_registration/
│
├── manage.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── event_registration/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── events/
    ├── migrations/
    │   ├── __init__.py
    │   ├── 0001_initial.py
    │   └── 0002_remove_registration_status_alter_event_capacity.py
    │
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── permissions.py
    ├── serializers.py
    ├── tests.py
    ├── urls.py
    └── views.py
```

## Requirements

Install the following before running the project:

- Python 3.11+
- Django
- Django REST Framework
- PostgreSQL
---

## Installation

### 1. Create Virtual Environment

```bash
python -m venv env
```

Activate it on Windows:

```bash
env\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```
# Cuspis Athlete Hub

Athlete and Fitness Management System built with **Python** and **Django**.

## Week 1 Scope â€“ Project Initialization & Django Setup

- Django project `CuspisAthleteHub` configured with SQLite, templates, static files, and media uploads.
- Registered apps:
  - `core` â€“ Home, About, Contact form, and login-protected Dashboard placeholder
  - `accounts` â€“ Authentication views (login/logout) and account overview
  - `athletes` â€“ Athlete profiles and personal records module
  - `coaches` â€“ Coach directory and schedule management module
  - `memberships` â€“ Membership plans and subscriptions module
  - `training_programs` â€“ Training programs module
  - `workouts` â€“ Workout plans and exercise library module
  - `sessions` â€“ Fitness class scheduling and booking module (named `sessions` to avoid colliding with `django.contrib.sessions`)
  - `progress` â€“ Athlete fitness progress records module
- Shared responsive base template using HTML5, CSS3, JavaScript, and Bootstrap 5.
- Environment-based configuration (`.env.example` + `.gitignore`) so secrets, SQLite DB, and uploads stay out of Git.

## Quick Start

```powershell
# 1. Create and copy local environment variables
Copy-Item .env.example .env

# 2. Apply database migrations
python manage.py migrate

# 3. Create an admin/test user
python manage.py createsuperuser

# 4. Run automated tests
python manage.py test

# 5. Start the development server
python manage.py runserver
```

## Folder Structure

```text
CuspisAthleteHub/
â”œâ”€â”€ manage.py
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ .env.example
â”œâ”€â”€ .gitignore
â”œâ”€â”€ CuspisAthleteHub/     # Project settings, URLs, WSGI/ASGI
â”œâ”€â”€ core/
â”œâ”€â”€ accounts/
â”œâ”€â”€ athletes/
â”œâ”€â”€ coaches/
â”œâ”€â”€ memberships/
â”œâ”€â”€ training_programs/
â”œâ”€â”€ workouts/
â”œâ”€â”€ sessions/
â”œâ”€â”€ progress/
â”œâ”€â”€ templates/            # Shared base.html, includes, and page templates
â”œâ”€â”€ static/               # CSS, JS, and static images
â””â”€â”€ media/                # User-uploaded files (git-ignored)
```


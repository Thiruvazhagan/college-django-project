# Django Foundations — Course Site

A beginner-friendly Django web application built as part of a college project. It demonstrates Django's **MTV (Model–Template–View)** architecture with user authentication, notification banners, template inheritance, static CSS, and a database-backed feedback form.

## Features

- **Home Page (`/`)**
  - **Login** and **Create Account** forms side by side
  - Real Django authentication (`authenticate`, `login`, `logout`) with password hashing and CSRF protection
  - Success/error notification banners via Django `messages` (e.g., *"Account created successfully for `<username>`! You can now log in."*)
  - Logged-in dashboard with quick links to **About Django**, **Feedback**, and a **Log out** button
- **About Page (`/about/`)**
  - Overview of Django and its *"batteries included"* philosophy
  - **MTV Architecture** breakdown (Model, Template, View)
  - Summary of key features demonstrated in the project
- **Feedback Page (`/feedback/`)**
  - 6-question course feedback form (name, optional email, overall rating, ease of understanding, favorite Django topic, and suggestions/questions)
  - Pre-fills the name field when a user is logged in
  - Saves responses to SQLite via the `Feedback` model
  - Displays a **"Feedback saved!"** confirmation banner and total response count
- **Django Admin (`/admin/`)**
  - `Feedback` model registered with list display, filters, and search fields for viewing submitted responses

## Tech Stack

- **Python** & **Django 6.1**
- **SQLite** (default database)
- **HTML5** (Django templates with inheritance via `base.html`)
- **CSS3** (`static/css/style.css`)

## Project Structure

```text
django_course/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── pages/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── static/
│   └── css/
│       └── style.css
├── templates/
│   └── pages/
│       ├── about.html
│       ├── base.html
│       ├── feedback.html
│       └── home.html
├── .gitignore
├── manage.py
└── README.md
```

## Routes

| URL | Name | Description |
| --- | --- | --- |
| `/` | `pages:home` | Home page with Login & Create Account forms |
| `/register/` | `pages:register` | Creates a new user account and shows a notification |
| `/logout/` | `pages:logout` | Logs the current user out (POST) |
| `/about/` | `pages:about` | Django course overview & MTV architecture |
| `/feedback/` | `pages:feedback` | Course feedback form saved to SQLite |
| `/admin/` | `admin:index` | Django admin panel (manage users & feedback) |

## Getting Started (Local Setup)

### 1. Clone the repository

```powershell
git clone https://github.com/Thiruvazhagan/college-django-project.git
cd college-django-project
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> **Windows PowerShell note:** If script execution is disabled, run this once and activate again:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

### 3. Install Django

```powershell
pip install django
```

### 4. Apply migrations and (optionally) create a superuser

```powershell
python manage.py migrate
python manage.py createsuperuser
```

### 5. Run the development server

```powershell
python manage.py runserver
```

Open your browser at **http://127.0.0.1:8000/**.

## Author

- **Thiruvazhagan** — [github.com/Thiruvazhagan](https://github.com/Thiruvazhagan)

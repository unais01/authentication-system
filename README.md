# DroDot Media - User Authentication System

A Django project with a complete user authentication system: custom user model, registration, login/logout, password change and reset, user profiles, role-based access control (Admin, Manager, Employee) and admin user management.

## Features

- Custom user model that logs in with **email** instead of username
- User registration (new users are always created as **Employee**)
- Login and logout
- Change password
- Forgot password and reset password by email
- Profile: view and update
- Role-based access: Admin, Manager, Employee
- Pages restricted by role (403 page for unauthorized access)
- Admin user management: list (with search and pagination), add, edit, deactivate and reactivate users
- Form validation, secure password hashing and CSRF protection

## Tech Stack

- Python 3.10+
- Django 5.2 (LTS)
- PostgreSQL
- Bootstrap 5 (loaded from a CDN, so an internet connection is needed for styling)
- python-decouple (reads settings from `.env`)

## Roles and Permissions

| Page | Admin | Manager | Employee |
|------|:-----:|:-------:|:--------:|
| Home, profile, change password | Yes | Yes | Yes |
| Employee dashboard | Yes | Yes | Yes |
| Manager dashboard | Yes | Yes | No |
| Admin dashboard | Yes | No | No |
| User management (list, add, edit, deactivate) | Yes | No | No |

## Setup Instructions

### 1. Prerequisites

- Python 3.10 or newer
- PostgreSQL installed and running

### 2. Get the code and create a virtual environment

```bash
cd drodot_auth
python -m venv venv
```

Activate it:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the PostgreSQL database

```bash
psql -U postgres -c "CREATE DATABASE drodot_auth;"
```

Or run `CREATE DATABASE drodot_auth;` from any PostgreSQL client.

### 5. Configure environment variables

Copy the example file and edit it:

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Generate a secret key and paste it into `.env` as `SECRET_KEY`:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Then set your PostgreSQL password in `DB_PASSWORD`. See the table below for all variables.

### 6. Run the migrations

```bash
python manage.py migrate
```

### 7. Create the first admin account

```bash
python manage.py createsuperuser
```

You will be asked for an email, first name, last name and password. Superusers are given the **Admin** role automatically.

### 8. Start the server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Environment Variables

| Variable | Required | Description |
|----------|:--------:|-------------|
| `SECRET_KEY` | Yes | Django secret key. Keep it private. |
| `DEBUG` | No | `True` for development. Defaults to `False`. |
| `ALLOWED_HOSTS` | No | Comma-separated hosts, e.g. `localhost,127.0.0.1` |
| `DB_NAME` | Yes | PostgreSQL database name |
| `DB_USER` | Yes | PostgreSQL user |
| `DB_PASSWORD` | Yes | PostgreSQL password |
| `DB_HOST` | No | Defaults to `localhost` |
| `DB_PORT` | No | Defaults to `5432` |
| `EMAIL_BACKEND` | No | Defaults to the console backend (emails print in the terminal) |
| `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_TLS`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` | No | SMTP settings, only needed for real emails |
| `DEFAULT_FROM_EMAIL` | No | Sender address for system emails |
| `BEHIND_PROXY` | No | Set to `True` only if a reverse proxy handles HTTPS |

## Using the Application

1. Register at `/accounts/register/`. New accounts are **Employees**.
2. Log in as the admin you created. Open **Users** in the navbar to add users, change roles, or deactivate accounts.
3. Log in as different roles to see the restrictions in action.

**Testing password reset locally:** with the default console email backend, the reset email is printed in the terminal running `runserver`. Copy the link from there.

### URLs

| URL | Description | Access |
|-----|-------------|--------|
| `/` | Home | Public |
| `/accounts/register/` | Register | Public |
| `/accounts/login/` | Login | Public |
| `/accounts/password-reset/` | Forgot password | Public |
| `/accounts/profile/` | View profile | Logged in |
| `/accounts/profile/edit/` | Update profile | Logged in |
| `/accounts/password-change/` | Change password | Logged in |
| `/dashboard/employee/` | Employee dashboard | All roles |
| `/dashboard/manager/` | Manager dashboard | Admin, Manager |
| `/dashboard/admin/` | Admin dashboard | Admin |
| `/accounts/users/` | User list, add, edit, deactivate | Admin |
| `/admin/` | Django admin site | Superusers |

## Project Structure

```
drodot_auth/
├── manage.py
├── requirements.txt
├── .env.example
├── config/          Project settings and root URLs
├── accounts/        Custom user model, auth views, profile, user management
├── dashboard/       Role-restricted dashboard pages
└── templates/       HTML templates (Bootstrap)
```

## Security Notes

- Passwords are hashed by Django and checked against four password validators.
- All forms are protected by CSRF tokens, and logout is POST-only.
- Users cannot choose their own role. Only an Admin can change roles.
- Deactivated users cannot log in, and active sessions end immediately.
- Password reset links expire after 1 hour and can be used only once.
- Login and password reset messages do not reveal whether an email is registered.

## Deploying to Production

1. Set `DEBUG=False` and set `ALLOWED_HOSTS` to your domain in `.env`.
2. Use a strong, unique `SECRET_KEY`.
3. Configure SMTP settings so password reset emails are really sent.
4. With `DEBUG=False`, the app redirects to HTTPS and sets secure cookies. Serve the site over HTTPS. If a reverse proxy such as Nginx handles HTTPS, set `BEHIND_PROXY=True`.
5. Run `python manage.py collectstatic` and have your web server serve the `staticfiles/` folder (needed for the Django admin site's styling).
6. Run the app with a production server such as Gunicorn, not `runserver`.
7. Run `python manage.py check --deploy` to review the remaining recommendations.

## Known Limitations

- No login rate limiting (a package such as `django-axes` can add this).
- No email verification on registration and no two-factor authentication.

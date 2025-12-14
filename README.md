# Student Management System (Flask)

A small but complete Student Management System built with Flask, SQLAlchemy, SQLite (by default), Bootstrap, and simple session-based auth (via Flask-Login). It supports CRUD for students, search, status filtering, pagination, CSV import/export, and a seeded admin account.

## Requirements

- Python 3.10+
- SQLite (bundled with Python)

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/seed.py     # creates DB, admin user, sample students
python run.py              # visit http://127.0.0.1:5000
```

### Default credentials

- Email: `admin@example.com`
- Password: `admin123`

You can change these in `scripts/seed.py` or by setting environment variables before running the seed script.

## Running Tests

```bash
pytest
```

## Configuration

Environment variables (optional):

- `SECRET_KEY` — defaults to `dev-secret-key`
- `DATABASE_URL` — defaults to `sqlite:///sms.db` (file in project root)
- `PER_PAGE` — pagination size (default 10)

You can create a `.env` file to set these; `python-dotenv` is loaded automatically.

## Project Structure

- `app/` — application package (factory, models, routes, forms, utils)
- `templates/` — Jinja templates (Bootstrap UI)
- `static/` — custom CSS
- `scripts/seed.py` — create database and seed data
- `tests/` — pytest tests for models and routes
- `run.py` — development entrypoint

## Features

- Login/logout flow with seeded admin
- Student CRUD with validation
- Search by name/email, filter by status, server-side pagination
- CSV import (append) and export (respects current filters)
- Flash messages for success/error cases
- No migrations required; tables are created on first run

## Acceptance checklist

- Create venv, install requirements, seed DB
- Run `python run.py`, open http://127.0.0.1:5000
- Login with seeded credentials
- Add/edit/delete/search/filter/paginate students
- Import CSV via UI, export current filter to CSV
- `pytest` passes

## Deployment (Make it Live)

### Option 1: Render.com (Recommended - Free Tier Available)

1. **Create a GitHub repository:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/student-management-system.git
   git push -u origin main
   ```

2. **Deploy on Render:**
   - Go to [render.com](https://render.com) and sign up/login
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name:** student-management-system (or any name)
     - **Environment:** Python 3
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `gunicorn wsgi:app`
   - Add Environment Variables:
     - `SECRET_KEY`: Generate a random secret key (use: `python -c "import secrets; print(secrets.token_hex(32))"`)
     - `ADMIN_EMAIL`: Your admin email (default: admin@example.com)
     - `ADMIN_PASSWORD`: Your admin password (default: admin123)
   - Click "Create Web Service"
   - After deployment, run the seed script via Render's shell or add it to build command

3. **Seed the database after deployment:**
   - In Render dashboard, open the Shell/Console
   - Run: `python scripts/seed.py`
   - Or add to build command: `pip install -r requirements.txt && python scripts/seed.py`

### Option 2: Railway.app (Free Tier Available)

1. **Install Railway CLI:**
   ```bash
   npm install -g @railway/cli
   railway login
   ```

2. **Deploy:**
   ```bash
   railway init
   railway up
   ```

3. **Set environment variables in Railway dashboard:**
   - `SECRET_KEY`: Generate a random secret key
   - `ADMIN_EMAIL`: Your admin email
   - `ADMIN_PASSWORD`: Your admin password

4. **Seed database:**
   ```bash
   railway run python scripts/seed.py
   ```

### Option 3: PythonAnywhere (Free Tier Available)

1. **Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)**

2. **Upload your code:**
   - Use the Files tab to upload your project
   - Or use Git: `git clone https://github.com/yourusername/student-management-system.git`

3. **Create a Web App:**
   - Go to Web tab → Add a new web app
   - Choose Flask and Python 3.10+
   - Set source code directory to your project folder

4. **Configure WSGI file:**
   - Edit the WSGI file to point to `wsgi.py`:
   ```python
   import sys
   path = '/home/yourusername/student-management-system'
   if path not in sys.path:
       sys.path.append(path)
   from wsgi import app
   ```

5. **Set environment variables in Web tab:**
   - `SECRET_KEY`, `ADMIN_EMAIL`, `ADMIN_PASSWORD`

6. **Run seed script in Bash console:**
   ```bash
   cd ~/student-management-system
   python3.10 scripts/seed.py
   ```

7. **Reload the web app**

### Important Notes for Production:

- **Change the default SECRET_KEY** - Generate a strong random key
- **Change admin credentials** - Don't use default admin@example.com/admin123
- **Database:** SQLite works for small apps, but consider PostgreSQL for production (Render/Railway provide free PostgreSQL)
- **HTTPS:** All these platforms provide HTTPS automatically

### Quick Secret Key Generator:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```




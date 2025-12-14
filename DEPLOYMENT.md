# Deployment Guide - Student Management System

## Quick Deploy to Render.com (Easiest Method)

### Step 1: Push to GitHub

1. Create a new repository on GitHub
2. In your project folder, run:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

### Step 2: Deploy on Render

1. Go to [https://render.com](https://render.com) and sign up (free)
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub account and select your repository
4. Fill in the details:
   - **Name:** student-management-system (or any name)
   - **Region:** Choose closest to you
   - **Branch:** main
   - **Root Directory:** (leave empty)
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn wsgi:app`
5. Click **"Advanced"** and add Environment Variables:
   - `SECRET_KEY` = (generate with: `python -c "import secrets; print(secrets.token_hex(32))"`)
   - `ADMIN_EMAIL` = your-email@example.com
   - `ADMIN_PASSWORD` = your-secure-password
6. Click **"Create Web Service"**
7. Wait for deployment (2-3 minutes)

### Step 3: Seed the Database

After deployment completes:

1. In Render dashboard, click on your service
2. Go to **"Shell"** tab (or use **"Logs"** to find the shell option)
3. Run:
   ```bash
   python scripts/seed.py
   ```
4. You should see: "Seed completed."

### Step 4: Access Your Live App

- Your app will be available at: `https://your-app-name.onrender.com`
- Login with the credentials you set in environment variables

---

## Alternative: Railway.app

1. Install Railway CLI:
   ```bash
   npm install -g @railway/cli
   ```

2. Login and deploy:
   ```bash
   railway login
   railway init
   railway up
   ```

3. Set environment variables in Railway dashboard:
   - `SECRET_KEY`
   - `ADMIN_EMAIL`
   - `ADMIN_PASSWORD`

4. Seed database:
   ```bash
   railway run python scripts/seed.py
   ```

---

## Generate Secure Secret Key

Run this command to generate a secure secret key:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Copy the output and use it as your `SECRET_KEY` environment variable.

---

## Troubleshooting

### App shows "Application Error"
- Check the logs in Render/Railway dashboard
- Make sure `SECRET_KEY` is set
- Verify the start command is correct: `gunicorn wsgi:app`

### Can't login after deployment
- Make sure you ran `python scripts/seed.py` after deployment
- Check that `ADMIN_EMAIL` and `ADMIN_PASSWORD` match what you're using

### Database not working
- SQLite should work on Render/Railway
- For production with many users, consider upgrading to PostgreSQL

---

## Share Your App

Once deployed, share the URL with your friends:
- Render: `https://your-app-name.onrender.com`
- Railway: `https://your-app-name.up.railway.app`
- PythonAnywhere: `https://yourusername.pythonanywhere.com`


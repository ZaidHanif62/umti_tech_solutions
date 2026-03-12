# 🚀 Deployment Guide

## Backend Deployment (Render)

### Step 1: Prepare Repository
1. Push code to GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/smartbiz.git
git push -u origin main
```

### Step 2: Create Render Account
1. Go to [render.com](https://render.com)
2. Sign up with GitHub

### Step 3: Create PostgreSQL Database
1. Click "New +" → "PostgreSQL"
2. Name: `smartbiz-db`
3. Click "Create Database"
4. Copy the **Internal Database URL**

### Step 4: Create Web Service
1. Click "New +" → "Web Service"
2. Connect GitHub repository
3. Configure:
   - **Name:** smartbiz-backend
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput`
   - **Start Command:** `gunicorn smartbiz_backend.wsgi:application`
   - **Plan:** Free

### Step 5: Environment Variables
Add these in Render dashboard:
```
SECRET_KEY=your-django-secret-key-here
DEBUG=False
DATABASE_URL=[paste Internal Database URL]
ALLOWED_HOSTS=smartbiz-backend.onrender.com
```

### Step 6: Deploy
Click "Create Web Service" - deployment will start automatically!

---

## Frontend Deployment (Vercel)

### Step 1: Create Vercel Account
1. Go to [vercel.com](https://vercel.com)
2. Sign up with GitHub

### Step 2: Import Project
1. Click "Add New" → "Project"
2. Import your GitHub repository
3. Select `frontend` as root directory

### Step 3: Configure
1. **Framework Preset:** Next.js
2. **Build Command:** `npm run build`
3. **Output Directory:** `.next`

### Step 4: Environment Variables
Add in Vercel dashboard:
```
NEXT_PUBLIC_API_URL=https://smartbiz-backend.onrender.com
```

### Step 5: Deploy
Click "Deploy" - Vercel will build and deploy automatically!

---

## Post-Deployment

### Update CORS Settings
In `backend/smartbiz_backend/settings.py`:
```python
CORS_ALLOWED_ORIGINS = [
    "https://SmartbizUmti.vercel.app",
]
```

### Create Superuser (Render)
1. Go to Render dashboard
2. Open Shell
3. Run: `python manage.py createsuperuser`

### Load Sample Data (Optional)
```bash
python manage.py shell < create_sample_data.py
```

---

## 🎉 Done!

Your app is live!
- **Frontend:** https://SmartbizUmti.vercel.app
- **Backend:** https://smartbiz-backend.onrender.com
- **Admin:** https://smartbiz-backend.onrender.com/admin
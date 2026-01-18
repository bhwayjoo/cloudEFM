# EFM Django - To-Do List Application

A simple, production-ready Django To-Do List application designed for deployment on DigitalOcean (App Platform and Droplet).

## 🚀 Features

- ✅ Add, View, and Delete tasks
- 🎨 Modern UI with Bootstrap 5
- 🔒 Production-ready security settings
- 🗄️ SQLite for development, PostgreSQL for production
- 📦 Whitenoise for static files serving
- 🌐 Ready for DigitalOcean deployment

## 📁 Project Structure

```
efm_django/
├── efm_django/                 # Django project settings
│   ├── __init__.py
│   ├── settings.py            # Main settings (env-based)
│   ├── urls.py                # Root URL configuration
│   ├── wsgi.py                # WSGI entry point
│   └── asgi.py                # ASGI entry point
├── tasks/                      # Tasks application
│   ├── __init__.py
│   ├── admin.py               # Admin configuration
│   ├── apps.py                # App configuration
│   ├── models.py              # Task model
│   ├── urls.py                # App URLs
│   └── views.py               # Views (list, delete)
├── templates/                  # HTML templates
│   ├── base.html              # Base template
│   └── tasks/
│       └── task_list.html     # Task list page
├── static/                     # Static files
│   └── css/
│       └── style.css
├── .env                        # Environment variables (local)
├── .env.example               # Environment template
├── .gitignore                 # Git ignore file
├── manage.py                  # Django management script
├── Procfile                   # DigitalOcean App Platform
├── requirements.txt           # Python dependencies
├── runtime.txt                # Python version
└── README.md                  # This file
```

## 🛠️ Local Development Setup

### Step 1: Create Virtual Environment

```bash
# Navigate to project directory
cd efm_django

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment

```bash
# Copy example env file (already done)
# Edit .env file with your settings
```

### Step 4: Run Migrations

```bash
python manage.py migrate
```

### Step 5: Create Superuser (Optional)

```bash
python manage.py createsuperuser
```

### Step 6: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 7: Run Development Server

```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

---

## ☁️ Deployment on DigitalOcean App Platform

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit - EFM Django To-Do App"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/efm_django.git
git push -u origin main
```

### Step 2: Create App on DigitalOcean

1. Go to [DigitalOcean App Platform](https://cloud.digitalocean.com/apps)
2. Click **Create App**
3. Connect your GitHub repository
4. Select the `efm_django` repository

### Step 3: Configure App Settings

**Build Command:**

```bash
pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
```

**Run Command:**

```bash
gunicorn efm_django.wsgi --log-file -
```

### Step 4: Add Environment Variables

In DigitalOcean App Settings, add:

| Variable               | Value                                                                                                                               |
| ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| `SECRET_KEY`           | Generate a secure key: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` |
| `DEBUG`                | `False`                                                                                                                             |
| `ALLOWED_HOSTS`        | `your-app-name.ondigitalocean.app`                                                                                                  |
| `CSRF_TRUSTED_ORIGINS` | `https://your-app-name.ondigitalocean.app`                                                                                          |
| `DATABASE_URL`         | Provided by DigitalOcean Managed Database                                                                                           |

### Step 5: Add PostgreSQL Database

1. In App Platform, click **Add Resource**
2. Select **Database** → **PostgreSQL**
3. The `DATABASE_URL` will be automatically injected

### Step 6: Deploy

Click **Deploy** and wait for the build to complete!

---

## 🖥️ Deployment on DigitalOcean Droplet

### Step 1: Create Droplet

1. Create Ubuntu 22.04 Droplet
2. SSH into your Droplet: `ssh root@your-droplet-ip`

### Step 2: Install Dependencies

```bash
# Update system
apt update && apt upgrade -y

# Install Python, pip, and other dependencies
apt install python3 python3-pip python3-venv nginx postgresql postgresql-contrib -y
```

### Step 3: Setup PostgreSQL

```bash
# Switch to postgres user
sudo -u postgres psql

# In PostgreSQL shell:
CREATE DATABASE efm_django;
CREATE USER efm_user WITH PASSWORD 'your_secure_password';
ALTER ROLE efm_user SET client_encoding TO 'utf8';
ALTER ROLE efm_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE efm_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE efm_django TO efm_user;
\q
```

### Step 4: Clone and Setup Project

```bash
# Create app directory
mkdir -p /var/www
cd /var/www

# Clone repository
git clone https://github.com/YOUR_USERNAME/efm_django.git
cd efm_django

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 5: Configure Environment

```bash
# Create .env file
nano .env
```

Add:

```
SECRET_KEY=your-production-secret-key
DEBUG=False
ALLOWED_HOSTS=your-domain.com,your-droplet-ip
CSRF_TRUSTED_ORIGINS=https://your-domain.com
DATABASE_URL=postgres://efm_user:your_secure_password@localhost:5432/efm_django
```

### Step 6: Run Migrations and Collect Static

```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

### Step 7: Setup Gunicorn Service

```bash
nano /etc/systemd/system/efm_django.service
```

Add:

```ini
[Unit]
Description=EFM Django Gunicorn Daemon
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/efm_django
ExecStart=/var/www/efm_django/venv/bin/gunicorn --workers 3 --bind unix:/var/www/efm_django/efm_django.sock efm_django.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
# Set permissions
chown -R www-data:www-data /var/www/efm_django

# Start service
systemctl start efm_django
systemctl enable efm_django
```

### Step 8: Configure Nginx

```bash
nano /etc/nginx/sites-available/efm_django
```

Add:

```nginx
server {
    listen 80;
    server_name your-domain.com your-droplet-ip;

    location /static/ {
        alias /var/www/efm_django/staticfiles/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/var/www/efm_django/efm_django.sock;
    }
}
```

```bash
# Enable site
ln -s /etc/nginx/sites-available/efm_django /etc/nginx/sites-enabled/
nginx -t
systemctl restart nginx
```

### Step 9: Setup SSL (Optional but Recommended)

```bash
apt install certbot python3-certbot-nginx -y
certbot --nginx -d your-domain.com
```

---

## 🔧 Environment Variables Reference

| Variable               | Description             | Default                   |
| ---------------------- | ----------------------- | ------------------------- |
| `SECRET_KEY`           | Django secret key       | Dev key (change in prod!) |
| `DEBUG`                | Debug mode              | `False`                   |
| `ALLOWED_HOSTS`        | Comma-separated hosts   | `localhost,127.0.0.1`     |
| `CSRF_TRUSTED_ORIGINS` | Comma-separated origins | `http://localhost`        |
| `DATABASE_URL`         | Database connection URL | SQLite                    |
| `SECURE_SSL_REDIRECT`  | Force HTTPS redirect    | `True` (when DEBUG=False) |

---

## 📝 License

MIT License - Feel free to use this project for learning and deployment demonstrations.

---

## 👨‍💻 Author

EFM Django - A Django deployment demonstration project.

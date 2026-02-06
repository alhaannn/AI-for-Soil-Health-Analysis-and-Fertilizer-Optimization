# 📦 Installation & Setup Guide

Complete step-by-step installation guide for the **AI for Soil Health Analysis and Fertilizer Optimization System**.

---

## 📋 Prerequisites

Before you begin, ensure you have:
- **Python 3.8 or higher** installed ([Download Python](https://www.python.org/downloads/))
- **Git** installed ([Download Git](https://git-scm.com/downloads))
- **pip** (Python package installer - comes with Python)
- A code editor (VS Code, PyCharm, or any text editor)

---

## 🚀 Installation Steps

### 1. Clone the Repository

```bash
git clone https://github.com/alhaannn/AI-for-Soil-Health-Analysis-and-Fertilizer-Optimization.git
cd AI-for-Soil-Health-Analysis-and-Fertilizer-Optimization
```

### 2. Create a Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install django
```

That's it! This project uses Django's built-in features and only requires Django itself.

### 4. Configure Environment Variables

#### Option A: Copy the example file (Recommended)
```bash
# On Windows
copy .env.example .env

# On macOS/Linux
cp .env.example .env
```

Then edit the `.env` file with your settings.

#### Option B: Set Environment Variables Manually

**On Windows (PowerShell):**
```powershell
$env:SECRET_KEY="your-secret-key-here"
$env:DEBUG="True"
$env:ALLOWED_HOSTS="localhost,127.0.0.1"
```

**On macOS/Linux (Bash):**
```bash
export SECRET_KEY="your-secret-key-here"
export DEBUG="True"
export ALLOWED_HOSTS="localhost,127.0.0.1"
```

#### 🔐 Generating a Secure SECRET_KEY

**Method 1: Use Django's built-in generator**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

**Method 2: Use an online generator**
Visit: https://djecrety.ir/

**⚠️ IMPORTANT:** Never use the default SECRET_KEY in production!

### 5. Run Database Migrations

```bash
python manage.py migrate
```

This creates the SQLite database with all necessary tables.

### 6. Create a Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

You'll be prompted to enter:
- **Username** (e.g., `admin`)
- **Email** (e.g., `admin@soilhealth.com`)
- **Password** (choose a strong password!)

**⚠️ SECURITY NOTE:** Change the default credentials if you used the ones from `.env.example`!

### 7. Populate Sample Data (Optional but Recommended)

```bash
python manage.py populate_data
```

This creates:
- 5 sample crops (Wheat, Rice, Corn, Tomato, Soybean)
- 4 sample soil tests with various health scores
- 23 sample alerts

### 8. Generate AI Recommendations (Optional)

```bash
python manage.py generate_recommendations
```

This generates fertilizer recommendations for all soil test and crop combinations.

### 9. Start the Development Server

```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

### 10. Access the Application

**Main Dashboard:** http://127.0.0.1:8000/
**Admin Panel:** http://127.0.0.1:8000/admin/

Login with the superuser credentials you created in Step 6.

---

## 🔧 Configuration Guide

### Environment Variables Explained

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `SECRET_KEY` | Django's secret key for cryptographic signing | Development key | ✅ Yes (production) |
| `DEBUG` | Enable/disable debug mode | `True` | No |
| `ALLOWED_HOSTS` | Comma-separated list of allowed hostnames | `localhost,127.0.0.1` | Yes (production) |

### Database Configuration

By default, the project uses **SQLite** (file-based database). For production, consider:
- PostgreSQL (recommended for production)
- MySQL
- MariaDB

To change the database, edit `soilhealth/settings.py` in the `DATABASES` section.

---

## 📊 Initial Setup Checklist

After installation, verify everything works:

- [ ] Server starts without errors
- [ ] Can access dashboard at http://127.0.0.1:8000/
- [ ] Can login to admin panel
- [ ] Sample data is visible (if you ran populate_data)
- [ ] Can create a new soil test
- [ ] Can generate a recommendation
- [ ] Charts are displaying on dashboard

---

## 🛠️ Troubleshooting

### Issue: "No module named 'django'"
**Solution:** Install Django
```bash
pip install django
```

### Issue: "SECRET_KEY setting must not be empty"
**Solution:** Set the SECRET_KEY environment variable or create a `.env` file

### Issue: Port 8000 already in use
**Solution:** Use a different port
```bash
python manage.py runserver 8080
```

### Issue: Database is locked
**Solution:** Close any other processes using the database, or delete `db.sqlite3` and run migrations again

### Issue: Static files not loading
**Solution:** Run collectstatic (for production deployment)
```bash
python manage.py collectstatic
```

### Issue: Permission denied errors
**Solution:** 
- Make sure you're in the correct directory
- Check file permissions
- On Unix systems, you might need: `chmod +x manage.py`

---

## 🔐 Security Best Practices

### For Development:
- ✅ Use the default settings
- ✅ Keep `DEBUG = True` for helpful error messages
- ✅ Use `localhost` only

### For Production:
- ⚠️ **Generate a new SECRET_KEY**
- ⚠️ **Set `DEBUG = False`**
- ⚠️ **Update `ALLOWED_HOSTS`** with your domain
- ⚠️ **Use a production database** (PostgreSQL)
- ⚠️ **Use HTTPS**
- ⚠️ **Change default admin credentials**
- ⚠️ **Enable CSRF protection** (enabled by default)
- ⚠️ **Set up proper logging**
- ⚠️ **Use environment variables** for all secrets

---

## 📁 Project Structure

```
AI-for-Soil-Health-Analysis-and-Fertilizer-Optimization/
├── .env.example          # Example environment variables
├── .gitignore           # Git ignore file
├── manage.py            # Django management script
├── README.md            # Main documentation
├── INSTALLATION.md      # This file
├── QUICKSTART.md        # Quick start guide
├── requirements.txt     # Python dependencies (optional)
│
├── soilhealth/          # Django project directory
│   ├── settings.py      # Project settings
│   ├── urls.py          # Root URL configuration
│   └── wsgi.py          # WSGI configuration
│
└── soil/                # Main application
    ├── models.py        # Database models
    ├── views.py         # View functions
    ├── forms.py         # Django forms
    ├── urls.py          # App URL configuration
    ├── admin.py         # Admin interface
    ├── utils.py         # Utility functions
    ├── recommendation_engine.py  # AI engine
    ├── templates/       # HTML templates
    └── management/      # Custom commands
        └── commands/
            ├── populate_data.py
            └── generate_recommendations.py
```

---

## 🔄 Updating the Project

To get the latest updates:

```bash
git pull origin main
python manage.py migrate
python manage.py collectstatic --noinput
```

---

## 🆘 Getting Help

If you encounter any issues:

1. **Check the Troubleshooting section** above
2. **Read the full README.md** for detailed documentation
3. **Check Django documentation:** https://docs.djangoproject.com/
4. **Open an issue** on GitHub with details about your problem

---

## 🎉 You're All Set!

Your AI Soil Health Analysis System is now ready to use!

**Next Steps:**
- Read the [QUICKSTART.md](QUICKSTART.md) for usage guide
- Explore the [README.md](README.md) for feature details
- Start analyzing soil health and getting AI recommendations!

---

**Happy Farming! 🌱🚜**

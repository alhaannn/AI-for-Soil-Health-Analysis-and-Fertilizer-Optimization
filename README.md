# 🌱 AI for Soil Health Analysis and Fertilizer Optimization

A Full-Stack Django Web Application that evaluates soil parameters and crop requirements using AI to recommend optimal fertilizer usage, reducing costs and environmental impact while maintaining soil health.

## 🎯 Features

### All 8 Features Implemented ✅

1. **Soil Test Data & Nutrient Profile Management**
   - Add, view, edit, and delete soil test records
   - Track N, P, K levels, pH, organic matter, and moisture
   - Automatic health score calculation (0-100)

2. **Crop Nutrient Requirement Analysis**
   - Manage crop database with nutrient requirements
   - Define pH ranges and growing seasons
   - Compare soil data against crop needs

3. **Soil Health Scoring & Classification**
   - AI-powered health scoring algorithm
   - Classification: Poor (0-40) | Average (41-60) | Good (61-80) | Excellent (81-100)
   - Weighted scoring based on NPK (40%), pH (30%), organic matter (20%), moisture (10%)

4. **AI-Based Fertilizer Recommendation Engine**
   - Rule-based AI engine for fertilizer recommendations
   - Calculates precise fertilizer types and quantities
   - Considers Urea, DAP, MOP, NPK complex, and organic matter

5. **Cost and Nutrient Efficiency Analysis**
   - Cost estimation based on fertilizer requirements
   - Efficiency scoring (0-100) for nutrient balance
   - Detailed breakdown of nutrient gaps

6. **Overuse and Deficiency Detection Alerts**
   - Automatic alert generation for nutrient issues
   - Severity levels: Critical, High, Medium, Low
   - Detects overuse (>150% requirement) and deficiency (<50% requirement)

7. **Soil Health Visualization Dashboard**
   - Interactive dashboard with Chart.js
   - Real-time statistics and metrics
   - Health distribution pie chart
   - Recent soil tests and alerts display

8. **Fertilizer Recommendation & Soil Health Reports**
   - Comprehensive AI-generated reports
   - Printable PDF format
   - Detailed recommendations with application timing
   - pH adjustment guidance

---

## 🛠️ Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Backend**: Django 6.0.2 (Python)
- **Database**: SQLite3
- **Charts**: Chart.js 4.4.0
- **Icons**: Bootstrap Icons

---

## 📂 Project Structure

```
AI for Soil Health Analysis and Fertilizer Optimization/
├── manage.py
├── db.sqlite3
├── soilhealth/              # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── soil/                    # Main application
    ├── models.py            # 4 models: SoilTest, Crop, FertilizerRecommendation, Alert
    ├── views.py             # 20+ views for CRUD operations
    ├── forms.py             # Django forms with Bootstrap styling
    ├── urls.py              # URL routing
    ├── admin.py             # Admin interface configuration
    ├── utils.py             # Health scoring & alert utilities
    ├── recommendation_engine.py  # AI recommendation engine
    ├── templates/soil/      # 15+ HTML templates
    │   ├── base.html
    │   ├── dashboard.html
    │   ├── soil_test_*.html
    │   ├── crop_*.html
    │   ├── recommendation_*.html
    │   ├── alert_list.html
    │   └── report.html
    └── management/commands/ # Custom management commands
        ├── populate_data.py
        └── generate_recommendations.py
```

---

## 🚀 Quick Start

> **⚠️ SECURITY NOTICE:** This project includes sample data and default credentials for demonstration purposes only. **DO NOT use these in production!** See the [Security Configuration](#-security-configuration) section below.

### Quick Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/alhaannn/AI-for-Soil-Health-Analysis-and-Fertilizer-Optimization.git
   cd AI-for-Soil-Health-Analysis-and-Fertilizer-Optimization
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment (First time setup)**
   ```bash
   # Copy the example environment file
   copy .env.example .env   # On Windows
   # OR
   cp .env.example .env     # On macOS/Linux
   
   # Edit .env and set your SECRET_KEY (see Security Configuration below)
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create admin user**
   ```bash
   python manage.py createsuperuser
   ```

6. **Load sample data (Optional)**
   ```bash
   python manage.py populate_data
   python manage.py generate_recommendations
   ```

7. **Start the server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - 🌐 **Dashboard**: http://127.0.0.1:8000/
   - ⚙️ **Admin Panel**: http://127.0.0.1:8000/admin/

📚 **For detailed installation instructions, troubleshooting, and configuration options, see [INSTALLATION.md](INSTALLATION.md)**

---

## 🔐 Security Configuration

### ⚠️ IMPORTANT: Before Using This Project

This project uses environment variables for sensitive configuration. **You MUST configure these before deployment:**

### Required Environment Variables

Create a `.env` file in the project root (copy from `.env.example`):

```bash
# Required: Generate a new secret key
SECRET_KEY=your-secret-key-here

# Set to False in production
DEBUG=True

# Add your domain in production
ALLOWED_HOSTS=localhost,127.0.0.1
```

### How to Generate a Secure SECRET_KEY

**Option 1: Using Django (Recommended)**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

**Option 2: Online Generator**
Visit: https://djecrety.ir/

### Security Checklist

- [ ] ✅ Generated a new `SECRET_KEY` (never use the default!)
- [ ] ✅ Created `.env` file with your configuration
- [ ] ✅ Changed admin credentials from defaults
- [ ] ✅ Set `DEBUG=False` for production
- [ ] ✅ Updated `ALLOWED_HOSTS` with your domain
- [ ] ✅ Verified `.gitignore` includes `.env` and `db.sqlite3`

### Default Credentials (Development Only)

**⚠️ These are for local testing only. Change immediately!**

If you used the sample `.env` file:
- Admin Username: `admin`
- Admin Password: `admin123`

**For production:** Create a new superuser with strong credentials:
```bash
python manage.py createsuperuser
```

---

## 📊 Database Models

### SoilTest
- Stores soil test data and nutrient profiles
- Fields: location, date, nitrogen, phosphorus, potassium, pH, organic_matter, moisture
- Auto-calculates health score

### Crop
- Stores crop nutrient requirements
- Fields: name, nutrient requirements (N, P, K), pH range, growing season

### FertilizerRecommendation
- AI-generated fertilizer recommendations
- Fields: soil_test (FK), crop (FK), recommendations, nutrient gaps, cost, efficiency score

### Alert
- Overuse and deficiency alerts
- Fields: soil_test (FK), alert_type, nutrient, severity, message, resolution status

---

## 🎨 User Interface

### Dashboard
- **Statistics Cards**: Total soil tests, crops, recommendations, alerts
- **Health Distribution Chart**: Pie chart showing soil health classifications
- **Recent Alerts**: Top 5 active alerts with severity levels
- **Recent Soil Tests**: Table with health scores and quick actions
- **Quick Actions**: Buttons for common tasks

### Soil Tests
- **List View**: Grid of cards showing key metrics
- **Detail View**: Full analysis with health score banner, nutrient cards, alerts, recommendations
- **Forms**: User-friendly forms with validation

### Crops
- **List View**: Table format with nutrient requirements
- **Detail View**: Nutrient requirements and growing conditions

### Recommendations
- **Request Form**: Select soil test + crop for AI analysis
- **List View**: Cards with efficiency scores and costs
- **Detail View**: Complete recommendation with fertilizer plan, application timing, alerts
- **Report View**: Printable PDF format

### Alerts
- **Active Alerts**: Color-coded by severity with resolution buttons
- **Resolved Alerts**: Historical tracking

---

## 🤖 AI Recommendation Engine

### Algorithm
The `FertilizerRecommendationEngine` uses a rule-based approach:

1. **Nutrient Gap Calculation**
   - Compares soil levels vs crop requirements
   - Identifies deficiencies and surpluses

2. **Fertilizer Selection**
   - Urea (46% N) for nitrogen deficiency
   - DAP (18% N, 46% P) for phosphorus deficiency
   - MOP (60% K) for potassium deficiency
   - Organic matter for low organic content

3. **Cost Estimation**
   - Based on fertilizer quantities and market rates
   - Total cost in ₹ (Rupees)

4. **Efficiency Scoring**
   - Nutrient balance (40%)
   - pH compatibility (30%)
   - Organic matter (20%)
   - Moisture adequacy (10%)

5. **Recommendations Generation**
   - Detailed text report
   - Application timing instructions
   - pH adjustment guidance
   - Best practices

---

## 📈 Sample Data

### Included Crops
1. Wheat (Winter crop, moderate nutrient needs)
2. Rice (Summer crop, flooded conditions)
3. Corn/Maize (High nutrient demand)
4. Tomato (High potassium requirement)
5. Soybean (Legume, fixes nitrogen)

### Included Soil Tests
- Field A - North Section (Good health, 83.89/100)
- Field B - South Section (Deficiencies detected)
- Field C - East Section (Over-fertilized, needs correction)
- Field D - West Section (Excellent health, ready for planting)

### Generated Data
- 12 AI recommendations (4 soil tests × 3 crops)
- 23 alerts (nutrient issues, pH imbalances, moisture problems)

---

## 🔧 Management Commands

### `populate_data`
Populates the database with sample crops, soil tests, and alerts.
```bash
python manage.py populate_data
```

### `generate_recommendations`
Generates AI recommendations for all soil test + crop combinations.
```bash
python manage.py generate_recommendations
```

---

## 🌐 URL Structure

| URL | View | Description |
|-----|------|-------------|
| `/` | Dashboard | Main dashboard with statistics |
| `/soil-tests/` | List | All soil tests |
| `/soil-tests/new/` | Create | Add new soil test |
| `/soil-tests/<id>/` | Detail | View soil test details |
| `/soil-tests/<id>/edit/` | Update | Edit soil test |
| `/soil-tests/<id>/delete/` | Delete | Remove soil test |
| `/crops/` | List | All crops |
| `/crops/new/` | Create | Add new crop |
| `/crops/<id>/` | Detail | View crop details |
| `/recommendations/` | List | All recommendations |
| `/recommendations/request/` | Create | Request new recommendation |
| `/recommendations/<id>/` | Detail | View recommendation |
| `/alerts/` | List | Active and resolved alerts |
| `/reports/<id>/` | Report | Printable PDF report |
| `/admin/` | Admin | Django admin panel |

---

## 🎯 Key Features Highlights

### ✅ CRUD Operations
- Complete Create, Read, Update, Delete for Soil Tests and Crops
- User-friendly forms with Bootstrap styling
- Confirmation dialogs for deletions

### ✅ AI Intelligence
- Automatic health score calculation
- Smart fertilizer recommendations
- Cost and efficiency optimization
- Alert generation based on thresholds

### ✅ User Experience
- Responsive Bootstrap 5 design
- Interactive charts and visualizations
- Color-coded health classifications
- Toast notifications for user actions
- Printable reports

### ✅ Data Visualization
- Chart.js pie chart for health distribution
- Color-coded badges for health scores
- Severity-based alert styling
- Nutrient gap indicators

---

## 🧪 Testing

### Manual Testing Checklist

1. **Soil Tests**
   - [ ] Create new soil test
   - [ ] View soil test list
   - [ ] View soil test details with health score
   - [ ] Edit existing soil test
   - [ ] Delete soil test

2. **Crops**
   - [ ] Add new crop
   - [ ] View crop list
   - [ ] View crop details
   - [ ] Edit crop information
   - [ ] Delete crop

3. **Recommendations**
   - [ ] Request new recommendation
   - [ ] View recommendation list
   - [ ] View detailed recommendation
   - [ ] Check fertilizer plan
   - [ ] Verify cost calculation
   - [ ] Print report

4. **Alerts**
   - [ ] View active alerts
   - [ ] Check severity levels
   - [ ] Resolve alerts
   - [ ] View resolved alerts

5. **Dashboard**
   - [ ] Verify statistics
   - [ ] Check health distribution chart
   - [ ] View recent alerts
   - [ ] View recent soil tests
   - [ ] Use quick action buttons

---

## 📝 Admin Panel Features

The Django admin panel at `/admin/` provides:

- **Custom List Displays**: Sorted columns with key information
- **Search Functionality**: Search by location, crop name, etc.
- **Filters**: Date, location, severity, crop filters
- **Bulk Actions**: Mark multiple alerts as resolved
- **Field Organization**: Grouped fieldsets for better UX
- **Calculated Fields**: Health scores displayed in admin

---

## 🔐 Security Notes

**For Production Deployment:**

1. Change the `SECRET_KEY` in `settings.py`
2. Set `DEBUG = False`
3. Update `ALLOWED_HOSTS` with your domain
4. Use a production database (PostgreSQL, MySQL)
5. Change admin credentials
6. Use environment variables for sensitive data
7. Enable HTTPS
8. Configure static file serving

---

## 📫 Support

For issues or questions about this project, please check:
- Django documentation: https://docs.djangoproject.com/
- Bootstrap documentation: https://getbootstrap.com/docs/
- Chart.js documentation: https://www.chartjs.org/docs/

---

## 📄 License

This project is built as an educational demonstration of AI-powered agricultural technology.

---

## 🙏 Acknowledgments

- Django Framework
- Bootstrap 5
- Chart.js
- Bootstrap Icons

---

**Built with ❤️ for sustainable agriculture**

*Version 1.0 - Full Implementation Complete*

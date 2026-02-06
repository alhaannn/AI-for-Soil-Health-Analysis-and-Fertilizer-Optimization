# 🚀 Quick Start Guide

## Get Started in 3 Minutes!

### Step 1: Navigate to Project
```bash
cd "c:\Users\HP Victus\OneDrive\Desktop\AI for Soil Health Analysis and Fertilizer Optimization"
```

### Step 2: Start the Server
```bash
python manage.py runserver
```

### Step 3: Open in Browser
Visit: **http://127.0.0.1:8000/**

---

## 🎯 What You Can Do Right Now

### Option 1: Explore the Dashboard
1. Open http://127.0.0.1:8000/
2. See statistics, charts, and recent data
3. Click "Quick Actions" to add data

### Option 2: Use Admin Panel
1. Go to http://127.0.0.1:8000/admin/
2. Login: `admin` / `admin123`
3. Browse all data with filters and search

### Option 3: Try Sample Data
We've already populated:
- ✅ 5 Crops (Wheat, Rice, Corn, Tomato, Soybean)
- ✅ 4 Soil Tests (with health scores)
- ✅ 12 AI Recommendations
- ✅ 23 Alerts (overuse/deficiency)

---

## 📱 Main Features to Try

### 1. View Soil Tests
- Click "Soil Tests" in navigation
- See cards with health scores
- Click any test to see full details

### 2. Add New Soil Test
- Click "New Soil Test" button
- Fill in the form:
  - Location: "My Farm Field"
  - Date: Today's date
  - Nitrogen: 50 kg/ha
  - Phosphorus: 30 kg/ha
  - Potassium: 200 kg/ha
  - pH: 6.5
  - Organic Matter: 3.5%
  - Moisture: 40%
- Submit and see the health score!

### 3. Get AI Recommendation
- Click "Recommendations" → "New Recommendation"
- Select a soil test
- Select a crop
- Click "Generate AI Recommendation"
- View detailed fertilizer plan with costs!

### 4. See Alerts
- Click "Alerts" in navigation
- View active alerts color-coded by severity
- Click "Mark Resolved" to close an alert

### 5. Print a Report
- Go to any recommendation
- Click "Print Report"
- Get a professional PDF report!

---

## 🎨 Navigation Guide

```
┌─────────────────────────────────────┐
│  🌱 Soil Health AI                  │ ← Logo (click for dashboard)
├─────────────────────────────────────┤
│  Dashboard | Soil Tests | Crops |   │ ← Main Navigation
│  Recommendations | Alerts | Admin   │
└─────────────────────────────────────┘
```

---

## 💡 Pro Tips

### For Best Experience:
1. **Start with Dashboard** - Get an overview of everything
2. **Check Sample Data** - See how it works before adding yours
3. **Use Admin Panel** - For advanced management and bulk operations
4. **Generate Reports** - Perfect for printing and sharing
5. **Resolve Alerts** - Keep your dashboard clean

### Common Workflows:

**Workflow 1: New Field Analysis**
1. Add Soil Test → 2. Select Crop → 3. Get Recommendation → 4. Check Alerts → 5. Print Report

**Workflow 2: Add New Crop**
1. Crops → 2. Add Crop → 3. Enter nutrient requirements → 4. Save

**Workflow 3: Monitor Soil Health**
1. Dashboard → 2. View Health Chart → 3. Click Poor/Average tests → 4. Check recommendations

---

## 🔧 Troubleshooting

### Server Won't Start?
```bash
python manage.py migrate
python manage.py runserver
```

### Page Not Loading?
- Make sure server is running
- Check URL: http://127.0.0.1:8000/ (not https)
- Try another browser

### No Data Showing?
```bash
python manage.py populate_data
python manage.py generate_recommendations
```

### Forgot Admin Password?
```bash
python manage.py changepassword admin
```

---

## 📊 Understanding the Dashboard

### Statistics Cards
- **Soil Tests**: Total tests in database
- **Registered Crops**: Available crop types
- **AI Recommendations**: Generated recommendations
- **Active Alerts**: Unresolved issues

### Health Distribution Chart
- **Green (Excellent)**: 81-100 score
- **Blue (Good)**: 61-80 score
- **Orange (Average)**: 41-60 score
- **Red (Poor)**: 0-40 score

### Quick Actions
- **New Soil Test**: Add soil data
- **Add Crop**: Register new crop type
- **Get Recommendation**: AI analysis

---

## 🎯 Feature Checklist

Try each feature:

- [ ] View Dashboard
- [ ] Browse Soil Tests
- [ ] Add New Soil Test
- [ ] View Crop List
- [ ] Add New Crop
- [ ] Request AI Recommendation
- [ ] View Recommendation Details
- [ ] Check Active Alerts
- [ ] Resolve an Alert
- [ ] Print a Report
- [ ] Use Admin Panel

---

## 🌐 URLs Quick Reference

| What | URL |
|------|-----|
| Dashboard | http://127.0.0.1:8000/ |
| Soil Tests | http://127.0.0.1:8000/soil-tests/ |
| Add Soil Test | http://127.0.0.1:8000/soil-tests/new/ |
| Crops | http://127.0.0.1:8000/crops/ |
| Add Crop | http://127.0.0.1:8000/crops/new/ |
| Recommendations | http://127.0.0.1:8000/recommendations/ |
| Get Recommendation | http://127.0.0.1:8000/recommendations/request/ |
| Alerts | http://127.0.0.1:8000/alerts/ |
| Admin Panel | http://127.0.0.1:8000/admin/ |

---

## 📖 Need More Help?

Check the full **README.md** for:
- Detailed feature explanations
- Technical architecture
- Database schema
- AI algorithm details
- Deployment instructions

---

**🎉 You're all set! Enjoy exploring your Soil Health AI System!**

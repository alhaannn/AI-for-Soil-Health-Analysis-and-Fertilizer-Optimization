"""Utility functions for soil health analysis"""

def calculate_health_score(soil_test):
    """
    Calculate soil health score (0-100) based on multiple factors
    
    Scoring breakdown:
    - NPK levels (40%): Based on balance and adequacy
    - pH balance (30%): Optimal range 6.0-7.5
    - Organic matter (20%): Higher is better (target 3-5%)
    - Moisture (10%): Optimal range 20-60%
    """
    score = 0
    
    # 1. NPK Score (40 points)
    # Optimal ranges: N: 40-60, P: 20-40, K: 150-250 kg/ha
    npk_score = 0
    
    # Nitrogen score
    if 40 <= soil_test.nitrogen <= 60:
        npk_score += 13.33
    elif 30 <= soil_test.nitrogen < 40 or 60 < soil_test.nitrogen <= 80:
        npk_score += 10
    elif 20 <= soil_test.nitrogen < 30 or 80 < soil_test.nitrogen <= 100:
        npk_score += 6
    else:
        npk_score += 3
    
    # Phosphorus score
    if 20 <= soil_test.phosphorus <= 40:
        npk_score += 13.33
    elif 15 <= soil_test.phosphorus < 20 or 40 < soil_test.phosphorus <= 50:
        npk_score += 10
    elif 10 <= soil_test.phosphorus < 15 or 50 < soil_test.phosphorus <= 60:
        npk_score += 6
    else:
        npk_score += 3
    
    # Potassium score
    if 150 <= soil_test.potassium <= 250:
        npk_score += 13.34
    elif 120 <= soil_test.potassium < 150 or 250 < soil_test.potassium <= 300:
        npk_score += 10
    elif 80 <= soil_test.potassium < 120 or 300 < soil_test.potassium <= 350:
        npk_score += 6
    else:
        npk_score += 3
    
    score += npk_score
    
    # 2. pH Score (30 points)
    if 6.0 <= soil_test.ph <= 7.5:
        score += 30
    elif 5.5 <= soil_test.ph < 6.0 or 7.5 < soil_test.ph <= 8.0:
        score += 20
    elif 5.0 <= soil_test.ph < 5.5 or 8.0 < soil_test.ph <= 8.5:
        score += 10
    else:
        score += 5
    
    # 3. Organic Matter Score (20 points)
    if 3.0 <= soil_test.organic_matter <= 5.0:
        score += 20
    elif 2.0 <= soil_test.organic_matter < 3.0 or 5.0 < soil_test.organic_matter <= 6.0:
        score += 15
    elif 1.0 <= soil_test.organic_matter < 2.0 or 6.0 < soil_test.organic_matter <= 8.0:
        score += 10
    else:
        score += 5
    
    # 4. Moisture Score (10 points)
    if 20 <= soil_test.moisture <= 60:
        score += 10
    elif 15 <= soil_test.moisture < 20 or 60 < soil_test.moisture <= 70:
        score += 7
    elif 10 <= soil_test.moisture < 15 or 70 < soil_test.moisture <= 80:
        score += 4
    else:
        score += 2
    
    return round(score, 2)


def classify_soil(score):
    """
    Classify soil based on health score
    
    Returns:
        str: Classification (Poor/Average/Good/Excellent)
    """
    if score >= 81:
        return "Excellent"
    elif score >= 61:
        return "Good"
    elif score >= 41:
        return "Average"
    else:
        return "Poor"


def detect_overuse(soil_test, crop):
    """
    Detect nutrient overuse (>150% of crop requirement)
    
    Returns:
        list: List of overused nutrients
    """
    overuse_issues = []
    
    if soil_test.nitrogen > crop.nitrogen_req * 1.5:
        overuse_issues.append({
            'nutrient': 'Nitrogen',
            'current': soil_test.nitrogen,
            'required': crop.nitrogen_req,
            'excess': soil_test.nitrogen - crop.nitrogen_req
        })
    
    if soil_test.phosphorus > crop.phosphorus_req * 1.5:
        overuse_issues.append({
            'nutrient': 'Phosphorus',
            'current': soil_test.phosphorus,
            'required': crop.phosphorus_req,
            'excess': soil_test.phosphorus - crop.phosphorus_req
        })
    
    if soil_test.potassium > crop.potassium_req * 1.5:
        overuse_issues.append({
            'nutrient': 'Potassium',
            'current': soil_test.potassium,
            'required': crop.potassium_req,
            'excess': soil_test.potassium - crop.potassium_req
        })
    
    return overuse_issues


def detect_deficiency(soil_test, crop):
    """
    Detect nutrient deficiency (<50% of crop requirement)
    
    Returns:
        list: List of deficient nutrients
    """
    deficiency_issues = []
    
    if soil_test.nitrogen < crop.nitrogen_req * 0.5:
        deficiency_issues.append({
            'nutrient': 'Nitrogen',
            'current': soil_test.nitrogen,
            'required': crop.nitrogen_req,
            'deficit': crop.nitrogen_req - soil_test.nitrogen
        })
    
    if soil_test.phosphorus < crop.phosphorus_req * 0.5:
        deficiency_issues.append({
            'nutrient': 'Phosphorus',
            'current': soil_test.phosphorus,
            'required': crop.phosphorus_req,
            'deficit': crop.phosphorus_req - soil_test.phosphorus
        })
    
    if soil_test.potassium < crop.potassium_req * 0.5:
        deficiency_issues.append({
            'nutrient': 'Potassium',
            'current': soil_test.potassium,
            'required': crop.potassium_req,
            'deficit': crop.potassium_req - soil_test.potassium
        })
    
    return deficiency_issues


def generate_alerts(soil_test, crop):
    """
    Generate alerts for a soil test and crop combination
    
    Returns:
        list: List of Alert dictionaries ready for creation
    """
    from .models import Alert
    
    alerts = []
    
    # Check for overuse
    overuse_issues = detect_overuse(soil_test, crop)
    for issue in overuse_issues:
        severity = 'high' if issue['excess'] > crop.nitrogen_req else 'medium'
        alerts.append({
            'soil_test': soil_test,
            'alert_type': 'overuse',
            'nutrient': issue['nutrient'],
            'severity': severity,
            'message': f"⚠️ {issue['nutrient']} overuse detected! Current: {issue['current']:.1f} kg/ha, "
                      f"Required: {issue['required']:.1f} kg/ha. Excess: {issue['excess']:.1f} kg/ha. "
                      f"This may lead to nutrient runoff and environmental damage."
        })
    
    # Check for deficiency
    deficiency_issues = detect_deficiency(soil_test, crop)
    for issue in deficiency_issues:
        severity = 'critical' if issue['deficit'] > crop.nitrogen_req * 0.5 else 'high'
        alerts.append({
            'soil_test': soil_test,
            'alert_type': 'deficiency',
            'nutrient': issue['nutrient'],
            'severity': severity,
            'message': f"🔴 {issue['nutrient']} deficiency detected! Current: {issue['current']:.1f} kg/ha, "
                      f"Required: {issue['required']:.1f} kg/ha. Deficit: {issue['deficit']:.1f} kg/ha. "
                      f"Immediate fertilization recommended."
        })
    
    # Check pH issues
    if soil_test.ph < crop.ph_min or soil_test.ph > crop.ph_max:
        severity = 'high' if abs(soil_test.ph - crop.ph_min) > 1.5 else 'medium'
        alerts.append({
            'soil_test': soil_test,
            'alert_type': 'ph_issue',
            'nutrient': 'pH',
            'severity': severity,
            'message': f"⚡ pH imbalance! Current pH: {soil_test.ph:.1f}, "
                      f"Required range: {crop.ph_min:.1f}-{crop.ph_max:.1f}. "
                      f"pH adjustment recommended for optimal {crop.name} growth."
        })
    
    # Check moisture
    if soil_test.moisture < 20:
        alerts.append({
            'soil_test': soil_test,
            'alert_type': 'moisture',
            'nutrient': 'Moisture',
            'severity': 'medium',
            'message': f"💧 Low soil moisture detected: {soil_test.moisture:.1f}%. "
                      f"Irrigation recommended to prevent crop stress."
        })
    elif soil_test.moisture > 70:
        alerts.append({
            'soil_test': soil_test,
            'alert_type': 'moisture',
            'nutrient': 'Moisture',
            'severity': 'medium',
            'message': f"💦 High soil moisture detected: {soil_test.moisture:.1f}%. "
                      f"Risk of waterlogging and root diseases. Improve drainage."
        })
    
    return alerts

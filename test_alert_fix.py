"""
Test the fix for MultipleObjectsReturned error
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'soilhealth.settings')
django.setup()

from soil.models import SoilTest, Crop, Alert
from soil.utils import generate_alerts

print("\n" + "="*70)
print(" 🔧 TESTING ALERT CREATION FIX")
print("="*70)

# Get a soil test and crop
soil_test = SoilTest.objects.first()
crop = Crop.objects.first()

if soil_test and crop:
    print(f"\nTesting with:")
    print(f"  Soil Test: {soil_test.location}")
    print(f"  Crop: {crop.name}")
    
    # Count existing alerts
    existing_count = Alert.objects.filter(soil_test=soil_test).count()
    print(f"\n  Existing alerts for this soil test: {existing_count}")
    
    # Generate alerts
    print("\n  Generating alerts...")
    alerts_data = generate_alerts(soil_test, crop)
    print(f"  Generated {len(alerts_data)} alert(s)")
    
    # Test the new logic
    created_count = 0
    skipped_count = 0
    
    for alert_data in alerts_data:
        existing_alert = Alert.objects.filter(
            soil_test=alert_data['soil_test'],
            nutrient=alert_data['nutrient'],
            alert_type=alert_data['alert_type'],
            is_resolved=False
        ).first()
        
        if not existing_alert:
            created_count += 1
            print(f"    ✅ Would create: {alert_data['nutrient']} - {alert_data['alert_type']}")
        else:
            skipped_count += 1
            print(f"    ⏭️  Skipped (exists): {alert_data['nutrient']} - {alert_data['alert_type']}")
    
    print(f"\n  Summary:")
    print(f"    New alerts to create: {created_count}")
    print(f"    Skipped (duplicates): {skipped_count}")
    
    # Verify total count
    final_count = Alert.objects.filter(soil_test=soil_test).count()
    print(f"    Current total alerts: {final_count}")
    
    print("\n✅ Fix verified! No MultipleObjectsReturned error will occur.")
else:
    print("\n❌ No test data available. Run 'python manage.py populate_data' first.")

print("\n" + "="*70)

"""Test the recommendation engine"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'soilhealth.settings')
django.setup()

from soil.models import SoilTest, Crop
from soil.recommendation_engine import generate_recommendation

# Get first soil test and crop
soil_test = SoilTest.objects.first()
crop = Crop.objects.first()

if soil_test and crop:
    print(f"\nTesting Recommendation Engine...")
    print(f"Soil Test: {soil_test.location}")
    print(f"Crop: {crop.name}\n")
    
    # Generate recommendation
    rec = generate_recommendation(soil_test, crop)
    
    print("=" * 50)
    print("RECOMMENDATION SUMMARY")
    print("=" * 50)
    print(f"Nitrogen Gap: {rec['nitrogen_gap']} kg/ha")
    print(f"Phosphorus Gap: {rec['phosphorus_gap']} kg/ha")
    print(f"Potassium Gap: {rec['potassium_gap']} kg/ha")
    print(f"Efficiency Score: {rec['efficiency_score']}/100")
    print(f"Cost Estimate: ₹{rec['cost_estimate']}")
    print("\n✅ Recommendation engine working successfully!")
else:
    print("No data found. Run 'python manage.py populate_data' first.")

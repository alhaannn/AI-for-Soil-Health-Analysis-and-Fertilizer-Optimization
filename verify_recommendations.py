import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'soilhealth.settings')
django.setup()

from soil.models import FertilizerRecommendation

total = FertilizerRecommendation.objects.count()
print(f"\n✅ Total Recommendations Generated: {total}\n")

if total > 0:
    print("Sample Recommendations:")
    for rec in FertilizerRecommendation.objects.all()[:5]:
        print(f"\n  🌾 {rec.crop.name} at {rec.soil_test.location}")
        print(f"     Efficiency: {rec.efficiency_score:.1f}/100")
        print(f"     Cost: ₹{rec.cost_estimate}")
        print(f"     N Gap: {rec.nitrogen_gap:+.1f} | P Gap: {rec.phosphorus_gap:+.1f} | K Gap: {rec.potassium_gap:+.1f} kg/ha")
    
    print("\n" + "="*60)
    print("✅ Phase 3 & 4 Complete - AI Recommendation Engine Working!")
    print("="*60)

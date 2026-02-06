from django.core.management.base import BaseCommand
from soil.models import SoilTest, Crop, FertilizerRecommendation
from soil.recommendation_engine import generate_recommendation

class Command(BaseCommand):
    help = 'Generate fertilizer recommendations for all soil tests and crops'

    def handle(self, *args, **options):
        self.stdout.write('Clearing existing recommendations...')
        FertilizerRecommendation.objects.all().delete()
        
        soil_tests = SoilTest.objects.all()
        crops = Crop.objects.all()
        
        if not soil_tests.exists():
            self.stdout.write(self.style.ERROR('No soil tests found. Run populate_data first.'))
            return
        
        if not crops.exists():
            self.stdout.write(self.style.ERROR('No crops found. Run populate_data first.'))
            return
        
        self.stdout.write(f'\nGenerating recommendations for {soil_tests.count()} soil tests and {crops.count()} crops...\n')
        
        recommendation_count = 0
        
        for soil_test in soil_tests:
            # Generate recommendations for 2-3 relevant crops per soil test
            for crop in crops[:3]:  # Limit to first 3 crops to avoid too many combinations
                try:
                    # Generate recommendation using AI engine
                    rec_data = generate_recommendation(soil_test, crop)
                    
                    # Create FertilizerRecommendation object
                    recommendation = FertilizerRecommendation.objects.create(
                        soil_test=soil_test,
                        crop=crop,
                        recommendations=rec_data['recommendations'],
                        nitrogen_gap=rec_data['nitrogen_gap'],
                        phosphorus_gap=rec_data['phosphorus_gap'],
                        potassium_gap=rec_data['potassium_gap'],
                        cost_estimate=rec_data['cost_estimate'],
                        efficiency_score=rec_data['efficiency_score']
                    )
                    
                    recommendation_count += 1
                    self.stdout.write(
                        f'  ✓ {soil_test.location} + {crop.name} '
                        f'(Efficiency: {rec_data["efficiency_score"]:.1f}, Cost: ₹{rec_data["cost_estimate"]})'
                    )
                
                except Exception as e:
                    self.stdout.write(
                        self.style.ERROR(f'  ✗ Failed for {soil_test.location} + {crop.name}: {str(e)}')
                    )
        
        self.stdout.write('\n' + '='*60)
        self.stdout.write(self.style.SUCCESS(f'✅ Generated {recommendation_count} recommendations!'))
        self.stdout.write('='*60)
        self.stdout.write(f'\n🔬 View recommendations at: http://127.0.0.1:8000/admin/soil/fertilizerrecommendation/')

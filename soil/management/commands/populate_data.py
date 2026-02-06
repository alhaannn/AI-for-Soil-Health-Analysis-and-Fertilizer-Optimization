from django.core.management.base import BaseCommand
from django.utils import timezone
from soil.models import Crop, SoilTest, FertilizerRecommendation, Alert
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Populate database with sample data for demonstration'

    def handle(self, *args, **options):
        self.stdout.write('Clearing existing data...')
        SoilTest.objects.all().delete()
        Crop.objects.all().delete()
        
        self.stdout.write('Creating sample crops...')
        
        # Create sample crops
        crops_data = [
            {
                'name': 'Wheat',
                'nitrogen_req': 120.0,
                'phosphorus_req': 60.0,
                'potassium_req': 40.0,
                'ph_min': 6.0,
                'ph_max': 7.5,
                'growing_season': 'Winter',
                'description': 'Major cereal crop requiring moderate nutrients'
            },
            {
                'name': 'Rice',
                'nitrogen_req': 100.0,
                'phosphorus_req': 40.0,
                'potassium_req': 40.0,
                'ph_min': 5.5,
                'ph_max': 7.0,
                'growing_season': 'Summer',
                'description': 'Staple food crop, grows well in flooded conditions'
            },
            {
                'name': 'Corn (Maize)',
                'nitrogen_req': 150.0,
                'phosphorus_req': 50.0,
                'potassium_req': 50.0,
                'ph_min': 5.8,
                'ph_max': 7.0,
                'growing_season': 'Summer',
                'description': 'High nutrient demand crop'
            },
            {
                'name': 'Tomato',
                'nitrogen_req': 80.0,
                'phosphorus_req': 40.0,
                'potassium_req': 150.0,
                'ph_min': 6.0,
                'ph_max': 7.0,
                'growing_season': 'Spring/Summer',
                'description': 'Vegetable crop with high potassium requirement'
            },
            {
                'name': 'Soybean',
                'nitrogen_req': 40.0,
                'phosphorus_req': 30.0,
                'potassium_req': 30.0,
                'ph_min': 6.0,
                'ph_max': 7.0,
                'growing_season': 'Summer',
                'description': 'Legume crop that fixes its own nitrogen'
            }
        ]
        
        crops = []
        for crop_data in crops_data:
            crop = Crop.objects.create(**crop_data)
            crops.append(crop)
            self.stdout.write(f'  ✓ Created crop: {crop.name}')
        
        self.stdout.write('\nCreating sample soil tests...')
        
        # Create sample soil tests
        soil_tests_data = [
            {
                'location': 'Field A - North Section',
                'date': date.today() - timedelta(days=5),
                'nitrogen': 45.0,
                'phosphorus': 25.0,
                'potassium': 180.0,
                'ph': 6.8,
                'organic_matter': 3.5,
                'moisture': 35.0,
                'notes': 'Good overall condition, recently fertilized'
            },
            {
                'location': 'Field B - South Section',
                'date': date.today() - timedelta(days=10),
                'nitrogen': 25.0,
                'phosphorus': 15.0,
                'potassium': 120.0,
                'ph': 5.5,
                'organic_matter': 2.0,
                'moisture': 20.0,
                'notes': 'Shows signs of nutrient deficiency'
            },
            {
                'location': 'Field C - East Section',
                'date': date.today() - timedelta(days=2),
                'nitrogen': 180.0,
                'phosphorus': 90.0,
                'potassium': 400.0,
                'ph': 8.2,
                'organic_matter': 6.5,
                'moisture': 75.0,
                'notes': 'Over-fertilized area, needs correction'
            },
            {
                'location': 'Field D - West Section',
                'date': date.today(),
                'nitrogen': 55.0,
                'phosphorus': 30.0,
                'potassium': 200.0,
                'ph': 7.0,
                'organic_matter': 4.2,
                'moisture': 45.0,
                'notes': 'Excellent soil health, ready for planting'
            }
        ]
        
        soil_tests = []
        for test_data in soil_tests_data:
            test = SoilTest.objects.create(**test_data)
            soil_tests.append(test)
            score = test.health_score()
            self.stdout.write(f'  ✓ Created soil test: {test.location} (Health Score: {score})')
        
        self.stdout.write('\nGenerating alerts...')
        
        # Generate alerts for each soil test with crops
        from soil.utils import generate_alerts
        
        alert_count = 0
        for soil_test in soil_tests:
            for crop in crops[:2]:  # Test with first 2 crops
                alerts_data = generate_alerts(soil_test, crop)
                for alert_data in alerts_data:
                    Alert.objects.create(**alert_data)
                    alert_count += 1
        
        self.stdout.write(f'  ✓ Generated {alert_count} alerts')
        
        self.stdout.write('\n' + '='*50)
        self.stdout.write(self.style.SUCCESS(f'✅ Sample data created successfully!'))
        self.stdout.write(f'  • {len(crops)} crops')
        self.stdout.write(f'  • {len(soil_tests)} soil tests')
        self.stdout.write(f'  • {alert_count} alerts')
        self.stdout.write('='*50)
        self.stdout.write('\n📊 Admin credentials:')
        self.stdout.write('   Username: admin')
        self.stdout.write('   Password: admin123')
        self.stdout.write(f'\n🌐 Access admin panel at: http://127.0.0.1:8000/admin/')

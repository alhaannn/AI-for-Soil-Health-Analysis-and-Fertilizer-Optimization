from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Count, Avg
from .models import SoilTest, Crop, FertilizerRecommendation, Alert
from .forms import SoilTestForm, CropForm, RecommendationRequestForm
from .recommendation_engine import generate_recommendation
from .utils import generate_alerts, calculate_health_score, classify_soil


def dashboard(request):
    """Main dashboard with statistics and charts"""
    
    # Gather statistics
    stats = {
        'total_soil_tests': SoilTest.objects.count(),
        'total_crops': Crop.objects.count(),
        'total_recommendations': FertilizerRecommendation.objects.count(),
        'total_alerts': Alert.objects.filter(is_resolved=False).count(),
    }
    
    # Recent soil tests with health scores
    recent_tests = SoilTest.objects.all()[:5]
    tests_with_scores = []
    for test in recent_tests:
        score = test.health_score()
        classification = classify_soil(score)
        tests_with_scores.append({
            'test': test,
            'score': score,
            'classification': classification
        })
    
    # Recent alerts
    recent_alerts = Alert.objects.filter(is_resolved=False)[:5]
    
    # Chart data - Health scores distribution
    all_tests = SoilTest.objects.all()
    health_data = {
        'excellent': 0,
        'good': 0,
        'average': 0,
        'poor': 0
    }
    
    for test in all_tests:
        score = calculate_health_score(test)
        classification = classify_soil(score).lower()
        if classification in health_data:
            health_data[classification] += 1
    
    context = {
        'stats': stats,
        'recent_tests': tests_with_scores,
        'recent_alerts': recent_alerts,
        'health_data': health_data,
    }
    
    return render(request, 'soil/dashboard.html', context)


# Soil Test Views
def soil_test_list(request):
    """List all soil tests"""
    tests = SoilTest.objects.all()
    tests_with_scores = []
    
    for test in tests:
        score = test.health_score()
        classification = classify_soil(score)
        tests_with_scores.append({
            'test': test,
            'score': score,
            'classification': classification
        })
    
    context = {'tests': tests_with_scores}
    return render(request, 'soil/soil_test_list.html', context)


def soil_test_create(request):
    """Create a new soil test"""
    if request.method == 'POST':
        form = SoilTestForm(request.POST)
        if form.is_valid():
            soil_test = form.save()
            messages.success(request, f'Soil test for {soil_test.location} created successfully!')
            return redirect('soil:soil_test_detail', pk=soil_test.pk)
    else:
        form = SoilTestForm()
    
    context = {'form': form, 'action': 'Create'}
    return render(request, 'soil/soil_test_form.html', context)


def soil_test_detail(request, pk):
    """View soil test details with health score and alerts"""
    soil_test = get_object_or_404(SoilTest, pk=pk)
    
    score = soil_test.health_score()
    classification = classify_soil(score)
    
    # Get related data
    recommendations = soil_test.recommendations.all()
    alerts = soil_test.alerts.filter(is_resolved=False)
    
    context = {
        'soil_test': soil_test,
        'score': score,
        'classification': classification,
        'recommendations': recommendations,
        'alerts': alerts,
    }
    
    return render(request, 'soil/soil_test_detail.html', context)


def soil_test_update(request, pk):
    """Update an existing soil test"""
    soil_test = get_object_or_404(SoilTest, pk=pk)
    
    if request.method == 'POST':
        form = SoilTestForm(request.POST, instance=soil_test)
        if form.is_valid():
            form.save()
            messages.success(request, f'Soil test for {soil_test.location} updated successfully!')
            return redirect('soil:soil_test_detail', pk=soil_test.pk)
    else:
        form = SoilTestForm(instance=soil_test)
    
    context = {'form': form, 'action': 'Update', 'soil_test': soil_test}
    return render(request, 'soil/soil_test_form.html', context)


def soil_test_delete(request, pk):
    """Delete a soil test"""
    soil_test = get_object_or_404(SoilTest, pk=pk)
    
    if request.method == 'POST':
        location = soil_test.location
        soil_test.delete()
        messages.success(request, f'Soil test for {location} deleted successfully!')
        return redirect('soil:soil_test_list')
    
    context = {'soil_test': soil_test}
    return render(request, 'soil/soil_test_confirm_delete.html', context)


# Crop Views
def crop_list(request):
    """List all crops"""
    crops = Crop.objects.all()
    context = {'crops': crops}
    return render(request, 'soil/crop_list.html', context)


def crop_create(request):
    """Create a new crop"""
    if request.method == 'POST':
        form = CropForm(request.POST)
        if form.is_valid():
            crop = form.save()
            messages.success(request, f'Crop {crop.name} created successfully!')
            return redirect('soil:crop_list')
    else:
        form = CropForm()
    
    context = {'form': form, 'action': 'Create'}
    return render(request, 'soil/crop_form.html', context)


def crop_detail(request, pk):
    """View crop details"""
    crop = get_object_or_404(Crop, pk=pk)
    recommendations = crop.recommendations.all()[:10]
    
    context = {
        'crop': crop,
        'recommendations': recommendations,
    }
    
    return render(request, 'soil/crop_detail.html', context)


def crop_update(request, pk):
    """Update an existing crop"""
    crop = get_object_or_404(Crop, pk=pk)
    
    if request.method == 'POST':
        form = CropForm(request.POST, instance=crop)
        if form.is_valid():
            form.save()
            messages.success(request, f'Crop {crop.name} updated successfully!')
            return redirect('soil:crop_detail', pk=crop.pk)
    else:
        form = CropForm(instance=crop)
    
    context = {'form': form, 'action': 'Update', 'crop': crop}
    return render(request, 'soil/crop_form.html', context)


def crop_delete(request, pk):
    """Delete a crop"""
    crop = get_object_or_404(Crop, pk=pk)
    
    if request.method == 'POST':
        name = crop.name
        crop.delete()
        messages.success(request, f'Crop {name} deleted successfully!')
        return redirect('soil:crop_list')
    
    context = {'crop': crop}
    return render(request, 'soil/crop_confirm_delete.html', context)


# Recommendation Views
def recommendation_request(request):
    """Request a new fertilizer recommendation"""
    if request.method == 'POST':
        form = RecommendationRequestForm(request.POST)
        if form.is_valid():
            soil_test = form.cleaned_data['soil_test']
            crop = form.cleaned_data['crop']
            
            # Generate recommendation using AI engine
            rec_data = generate_recommendation(soil_test, crop)
            
            # Create or update recommendation
            recommendation, created = FertilizerRecommendation.objects.update_or_create(
                soil_test=soil_test,
                crop=crop,
                defaults={
                    'recommendations': rec_data['recommendations'],
                    'nitrogen_gap': rec_data['nitrogen_gap'],
                    'phosphorus_gap': rec_data['phosphorus_gap'],
                    'potassium_gap': rec_data['potassium_gap'],
                    'cost_estimate': rec_data['cost_estimate'],
                    'efficiency_score': rec_data['efficiency_score']
                }
            )
            
            # Generate alerts
            alerts_data = generate_alerts(soil_test, crop)
            for alert_data in alerts_data:
                # Check if a similar unresolved alert already exists
                existing_alert = Alert.objects.filter(
                    soil_test=alert_data['soil_test'],
                    nutrient=alert_data['nutrient'],
                    alert_type=alert_data['alert_type'],
                    is_resolved=False
                ).first()
                
                # Only create if no similar unresolved alert exists
                if not existing_alert:
                    Alert.objects.create(**alert_data)
            
            action = 'generated' if created else 'updated'
            messages.success(request, f'Recommendation {action} successfully!')
            return redirect('soil:recommendation_detail', pk=recommendation.pk)
    else:
        form = RecommendationRequestForm()
    
    context = {'form': form}
    return render(request, 'soil/recommendation_request.html', context)


def recommendation_list(request):
    """List all recommendations"""
    recommendations = FertilizerRecommendation.objects.all()
    context = {'recommendations': recommendations}
    return render(request, 'soil/recommendation_list.html', context)


def recommendation_detail(request, pk):
    """View recommendation details"""
    recommendation = get_object_or_404(FertilizerRecommendation, pk=pk)
    
    # Get related alerts
    alerts = Alert.objects.filter(
        soil_test=recommendation.soil_test
    ).filter(is_resolved=False)
    
    context = {
        'recommendation': recommendation,
        'alerts': alerts,
    }
    
    return render(request, 'soil/recommendation_detail.html', context)


# Alert Views
def alert_list(request):
    """List all alerts"""
    all_alerts = Alert.objects.all()
    active_alerts = all_alerts.filter(is_resolved=False)
    resolved_alerts = all_alerts.filter(is_resolved=True)
    
    context = {
        'active_alerts': active_alerts,
        'resolved_alerts': resolved_alerts,
    }
    
    return render(request, 'soil/alert_list.html', context)


def alert_resolve(request, pk):
    """Mark an alert as resolved"""
    alert = get_object_or_404(Alert, pk=pk)
    
    from django.utils import timezone
    alert.is_resolved = True
    alert.resolved_at = timezone.now()
    alert.save()
    
    messages.success(request, 'Alert marked as resolved!')
    return redirect('soil:alert_list')


# Report View
def report_view(request, pk):
    """Generate printable report for a recommendation"""
    recommendation = get_object_or_404(FertilizerRecommendation, pk=pk)
    
    soil_test = recommendation.soil_test
    score = soil_test.health_score()
    classification = classify_soil(score)
    
    alerts = Alert.objects.filter(
        soil_test=recommendation.soil_test
    ).filter(is_resolved=False)
    
    context = {
        'recommendation': recommendation,
        'soil_test': soil_test,
        'score': score,
        'classification': classification,
        'alerts': alerts,
    }
    
    return render(request, 'soil/report.html', context)

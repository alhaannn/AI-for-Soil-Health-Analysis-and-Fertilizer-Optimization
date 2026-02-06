from django.urls import path
from . import views

app_name = 'soil'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Soil Test URLs
    path('soil-tests/', views.soil_test_list, name='soil_test_list'),
    path('soil-tests/new/', views.soil_test_create, name='soil_test_create'),
    path('soil-tests/<int:pk>/', views.soil_test_detail, name='soil_test_detail'),
    path('soil-tests/<int:pk>/edit/', views.soil_test_update, name='soil_test_update'),
    path('soil-tests/<int:pk>/delete/', views.soil_test_delete, name='soil_test_delete'),
    
    # Crop URLs
    path('crops/', views.crop_list, name='crop_list'),
    path('crops/new/', views.crop_create, name='crop_create'),
    path('crops/<int:pk>/', views.crop_detail, name='crop_detail'),
    path('crops/<int:pk>/edit/', views.crop_update, name='crop_update'),
    path('crops/<int:pk>/delete/', views.crop_delete, name='crop_delete'),
    
    # Recommendation URLs
    path('recommendations/', views.recommendation_list, name='recommendation_list'),
    path('recommendations/request/', views.recommendation_request, name='recommendation_request'),
    path('recommendations/<int:pk>/', views.recommendation_detail, name='recommendation_detail'),
    
    # Alert URLs
    path('alerts/', views.alert_list, name='alert_list'),
    path('alerts/<int:pk>/resolve/', views.alert_resolve, name='alert_resolve'),
    
    # Report
    path('reports/<int:pk>/', views.report_view, name='report_view'),
]

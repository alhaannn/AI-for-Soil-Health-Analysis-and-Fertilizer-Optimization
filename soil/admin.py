from django.contrib import admin
from .models import SoilTest, Crop, FertilizerRecommendation, Alert

@admin.register(SoilTest)
class SoilTestAdmin(admin.ModelAdmin):
    list_display = ['location', 'date', 'nitrogen', 'phosphorus', 'potassium', 'ph', 'get_health_score']
    list_filter = ['date', 'location']
    search_fields = ['location', 'notes']
    date_hierarchy = 'date'
    
    fieldsets = (
        ('Location & Date', {
            'fields': ('location', 'date')
        }),
        ('Nutrient Levels', {
            'fields': ('nitrogen', 'phosphorus', 'potassium')
        }),
        ('Soil Properties', {
            'fields': ('ph', 'organic_matter', 'moisture')
        }),
        ('Additional Information', {
            'fields': ('notes',),
            'classes': ('collapse',)
        }),
    )
    
    def get_health_score(self, obj):
        score = obj.health_score()
        from .utils import classify_soil
        classification = classify_soil(score)
        return f"{score} ({classification})"
    get_health_score.short_description = 'Health Score'


@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ['name', 'nitrogen_req', 'phosphorus_req', 'potassium_req', 'ph_range', 'growing_season']
    search_fields = ['name', 'description']
    list_filter = ['growing_season']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'growing_season', 'description')
        }),
        ('Nutrient Requirements', {
            'fields': ('nitrogen_req', 'phosphorus_req', 'potassium_req')
        }),
        ('pH Requirements', {
            'fields': ('ph_min', 'ph_max')
        }),
    )
    
    def ph_range(self, obj):
        return f"{obj.ph_min} - {obj.ph_max}"
    ph_range.short_description = 'pH Range'


@admin.register(FertilizerRecommendation)
class FertilizerRecommendationAdmin(admin.ModelAdmin):
    list_display = ['get_location', 'crop', 'efficiency_score', 'cost_estimate', 'created_at']
    list_filter = ['crop', 'created_at']
    search_fields = ['soil_test__location', 'crop__name']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Reference', {
            'fields': ('soil_test', 'crop')
        }),
        ('Nutrient Analysis', {
            'fields': ('nitrogen_gap', 'phosphorus_gap', 'potassium_gap')
        }),
        ('Recommendations', {
            'fields': ('recommendations', 'efficiency_score', 'cost_estimate')
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def get_location(self, obj):
        return obj.soil_test.location
    get_location.short_description = 'Location'


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['get_location', 'alert_type', 'nutrient', 'severity', 'is_resolved', 'created_at']
    list_filter = ['alert_type', 'severity', 'is_resolved', 'created_at']
    search_fields = ['soil_test__location', 'nutrient', 'message']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Alert Details', {
            'fields': ('soil_test', 'alert_type', 'nutrient', 'severity')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Status', {
            'fields': ('is_resolved', 'resolved_at')
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_as_resolved']
    
    def get_location(self, obj):
        return obj.soil_test.location
    get_location.short_description = 'Location'
    
    def mark_as_resolved(self, request, queryset):
        from django.utils import timezone
        updated = queryset.update(is_resolved=True, resolved_at=timezone.now())
        self.message_user(request, f'{updated} alert(s) marked as resolved.')
    mark_as_resolved.short_description = 'Mark selected alerts as resolved'

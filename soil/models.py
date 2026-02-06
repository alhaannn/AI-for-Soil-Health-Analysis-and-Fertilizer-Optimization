from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class SoilTest(models.Model):
    """Store soil test data and nutrient profiles"""
    location = models.CharField(max_length=200, help_text="Farm/Field location")
    date = models.DateField(help_text="Date of soil test")
    
    # Nutrient levels (in kg/ha or ppm)
    nitrogen = models.FloatField(
        validators=[MinValueValidator(0)],
        help_text="Nitrogen content (kg/ha)"
    )
    phosphorus = models.FloatField(
        validators=[MinValueValidator(0)],
        help_text="Phosphorus content (kg/ha)"
    )
    potassium = models.FloatField(
        validators=[MinValueValidator(0)],
        help_text="Potassium content (kg/ha)"
    )
    
    # Soil properties
    ph = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(14)],
        help_text="Soil pH level (0-14)"
    )
    organic_matter = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Organic matter percentage (%)"
    )
    moisture = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Soil moisture percentage (%)"
    )
    
    # Additional info
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-date']
    
    def __str__(self):
        return f"Soil Test - {self.location} ({self.date})"
    
    def health_score(self):
        """Calculate soil health score (0-100)"""
        from .utils import calculate_health_score
        return calculate_health_score(self)


class Crop(models.Model):
    """Store crop nutrient requirements and growing conditions"""
    name = models.CharField(max_length=100, unique=True)
    
    # Nutrient requirements (in kg/ha)
    nitrogen_req = models.FloatField(
        validators=[MinValueValidator(0)],
        help_text="Required nitrogen (kg/ha)"
    )
    phosphorus_req = models.FloatField(
        validators=[MinValueValidator(0)],
        help_text="Required phosphorus (kg/ha)"
    )
    potassium_req = models.FloatField(
        validators=[MinValueValidator(0)],
        help_text="Required potassium (kg/ha)"
    )
    
    # pH requirements
    ph_min = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(14)],
        help_text="Minimum pH requirement"
    )
    ph_max = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(14)],
        help_text="Maximum pH requirement"
    )
    
    # Growing info
    growing_season = models.CharField(
        max_length=50,
        help_text="Primary growing season"
    )
    description = models.TextField(blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name


class FertilizerRecommendation(models.Model):
    """AI-generated fertilizer recommendations"""
    soil_test = models.ForeignKey(
        SoilTest,
        on_delete=models.CASCADE,
        related_name='recommendations'
    )
    crop = models.ForeignKey(
        Crop,
        on_delete=models.CASCADE,
        related_name='recommendations'
    )
    
    # Recommendations
    recommendations = models.TextField(
        help_text="Detailed fertilizer recommendations"
    )
    
    # Nutrient gaps
    nitrogen_gap = models.FloatField(help_text="N deficiency/surplus (kg/ha)")
    phosphorus_gap = models.FloatField(help_text="P deficiency/surplus (kg/ha)")
    potassium_gap = models.FloatField(help_text="K deficiency/surplus (kg/ha)")
    
    # Cost analysis
    cost_estimate = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Estimated fertilizer cost"
    )
    
    # Efficiency score (0-100)
    efficiency_score = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Nutrient efficiency score (0-100)"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Recommendation for {self.crop.name} at {self.soil_test.location}"


class Alert(models.Model):
    """Overuse and deficiency detection alerts"""
    ALERT_TYPES = [
        ('overuse', 'Nutrient Overuse'),
        ('deficiency', 'Nutrient Deficiency'),
        ('ph_issue', 'pH Imbalance'),
        ('moisture', 'Moisture Issue'),
    ]
    
    SEVERITY_LEVELS = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    soil_test = models.ForeignKey(
        SoilTest,
        on_delete=models.CASCADE,
        related_name='alerts'
    )
    
    alert_type = models.CharField(max_length=20, choices=ALERT_TYPES)
    nutrient = models.CharField(
        max_length=50,
        help_text="Affected nutrient/property"
    )
    severity = models.CharField(max_length=20, choices=SEVERITY_LEVELS)
    message = models.TextField(help_text="Alert message and recommendations")
    
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.get_severity_display()} {self.get_alert_type_display()} - {self.soil_test.location}"

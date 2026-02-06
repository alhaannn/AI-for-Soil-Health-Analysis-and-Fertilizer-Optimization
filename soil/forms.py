from django import forms
from .models import SoilTest, Crop, FertilizerRecommendation

class SoilTestForm(forms.ModelForm):
    """Form for creating/editing soil tests"""
    
    class Meta:
        model = SoilTest
        fields = ['location', 'date', 'nitrogen', 'phosphorus', 'potassium', 
                  'ph', 'organic_matter', 'moisture', 'notes']
        widgets = {
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Field A - North Section'
            }),
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'nitrogen': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'kg/ha',
                'step': '0.1',
                'min': '0'
            }),
            'phosphorus': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'kg/ha',
                'step': '0.1',
                'min': '0'
            }),
            'potassium': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'kg/ha',
                'step': '0.1',
                'min': '0'
            }),
            'ph': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0-14',
                'step': '0.1',
                'min': '0',
                'max': '14'
            }),
            'organic_matter': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '%',
                'step': '0.1',
                'min': '0',
                'max': '100'
            }),
            'moisture': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '%',
                'step': '0.1',
                'min': '0',
                'max': '100'
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Additional notes about the soil test...'
            }),
        }


class CropForm(forms.ModelForm):
    """Form for creating/editing crops"""
    
    class Meta:
        model = Crop
        fields = ['name', 'nitrogen_req', 'phosphorus_req', 'potassium_req',
                  'ph_min', 'ph_max', 'growing_season', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Wheat'
            }),
            'nitrogen_req': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'kg/ha',
                'step': '0.1',
                'min': '0'
            }),
            'phosphorus_req': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'kg/ha',
                'step': '0.1',
                'min': '0'
            }),
            'potassium_req': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'kg/ha',
                'step': '0.1',
                'min': '0'
            }),
            'ph_min': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Min pH',
                'step': '0.1',
                'min': '0',
                'max': '14'
            }),
            'ph_max': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Max pH',
                'step': '0.1',
                'min': '0',
                'max': '14'
            }),
            'growing_season': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Winter, Summer, Spring/Summer'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Description of the crop...'
            }),
        }


class RecommendationRequestForm(forms.Form):
    """Form for requesting a fertilizer recommendation"""
    
    soil_test = forms.ModelChoiceField(
        queryset=SoilTest.objects.all(),
        empty_label="Select a soil test...",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    crop = forms.ModelChoiceField(
        queryset=Crop.objects.all(),
        empty_label="Select a crop...",
        widget=forms.Select(attrs={'class': 'form-control'})
    )

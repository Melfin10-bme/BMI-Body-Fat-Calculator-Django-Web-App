from django import forms
from .models import HealthData

class HealthForm(forms.ModelForm):
    class Meta:
        model = HealthData
        fields = ['name', 'age', 'gender', 'height', 'weight']
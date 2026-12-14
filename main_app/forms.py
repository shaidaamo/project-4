from .models import Plant, Reminder, CareLog
from django import forms

class PlantForm(forms.ModelForm):
    class Meta:
        model=Plant
        fields=['name','species','date_added','notes']

from .models import Plant, Reminder, CareLog
from django import forms

class PlantForm(forms.ModelForm):
    class Meta:
        model=Plant
        fields=['name','species','photo','date_added','notes']
        widgets = {
            "date_added": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

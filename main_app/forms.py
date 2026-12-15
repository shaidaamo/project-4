from .models import Plant, Reminder, CareLog
from django import forms

class PlantForm(forms.ModelForm):
    class Meta:
        model=Plant
        fields=['name','species','photo','date_added','notes']
        widgets = {
            "date_added": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }
class CareLogForm(forms.ModelForm):
    class Meta:
            model=CareLog
            fields=['plant_name','care_type','care_date','log_notes']
            widgets = {
                "care_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            }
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
        model = CareLog
        fields = ['care_type', 'care_date', 'log_notes']
        widgets = {
            "care_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
        }
class ReminderForm(forms.ModelForm):        
    class Meta:
            model = Reminder
            fields = ['rem_care_type', 'rem_date', 'rem_notes']
            widgets = {
                "rem_date": forms.DateTimeInput(
                    attrs={"type": "datetime-local"},
                    format="%Y-%m-%dT%H:%M",
                ),
            }
class ReminderUpdateForm(ReminderForm):
    class Meta(ReminderForm.Meta):
        fields = ['rem_care_type', 'rem_date', 'rem_notes', 'is_completed']            
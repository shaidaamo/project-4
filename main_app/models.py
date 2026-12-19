from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Plant(models.Model):
    name = models.CharField(max_length=80)
    species = models.CharField(max_length=80, blank=True)
    photo = models.ImageField(upload_to="plants/", blank=True)
    date_added = models.DateField()
    notes = models.TextField(blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="plants")

    def __str__(self):
        return f"{self.name}"

    class Meta:
        db_table = "plants"
class CareLog(models.Model):
    plant_name = models.ForeignKey(Plant,on_delete=models.CASCADE, related_name="care_logs")
    CARE_TYPES = [
        ("water", "Watering"),
        ("fertilize", "Fertilizing"),
        ("prune", "Pruning"),
        ("repot", "Repotting"),
    ]
    care_type = models.CharField(max_length=20, choices=CARE_TYPES, default="water")
    care_date = models.DateTimeField()
    log_notes = models.TextField(blank=True)

class Reminder(models.Model):
    plant_rem = models.ForeignKey(Plant,on_delete=models.CASCADE, related_name="reminders")
    CARE_TYPES = [
            ("Watering", "Watering"),
            ("Fertilizing", "Fertilizing"),
            ("Pruning", "Pruning"),
            ("Repotting", "Repotting"),
        ]
    rem_care_type = models.CharField(max_length=20, choices=CARE_TYPES, default="water")
    rem_date = models.DateTimeField()
    rem_notes = models.TextField(blank=True)
    is_completed = models.BooleanField(default=False)
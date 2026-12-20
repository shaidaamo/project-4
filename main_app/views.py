from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Plant, Reminder, CareLog
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from .forms import PlantForm,CareLogForm, ReminderForm, ReminderUpdateForm
from django.utils import timezone

def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('/dashboard')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def dashboard(request):
    now = timezone.now()
    today = timezone.localdate()
    reminders = Reminder.objects.filter(plant_rem__owner=request.user, is_completed=False)
    overdue = reminders.filter(rem_date__lt=now)
    due_today = reminders.filter(rem_date__date=today, rem_date__gte=now)
    plants = Plant.objects.all()
    return render(request, 'dashboard.html',{'overdue': overdue,'due_today': due_today, 'plants':plants})

class PlantCreate(LoginRequiredMixin, CreateView):
    model = Plant
    template_name = 'plant_form.html'
    form_class = PlantForm
    success_url = "/plants"

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)
    
class PlantsListView(ListView):
    model=Plant
    template_name='plants_list.html'
    context_object_name = 'plants'
    def get_queryset(self):
        return Plant.objects.filter(owner=self.request.user)
class PlantDetailView(LoginRequiredMixin, DetailView):
    model = Plant
    template_name = 'plant_details.html'
    context_object_name = 'plant'
    pk_url_kwarg = 'plant_id'    
    
class PlantUpdateView(LoginRequiredMixin,UpdateView):
    model = Plant
    template_name = 'plant_form.html'
    form_class = PlantForm
    success_url = "/plants/"
    pk_url_kwarg = 'plant_id' 

class PlantDeleteView(LoginRequiredMixin,DeleteView):
    model= Plant
    success_url='/plants/'
    pk_url_kwarg='plant_id'    

@login_required
def carelog_create(request, plant_id):
    plant = Plant.objects.get(id=plant_id, owner=request.user)  
    if request.method == 'POST':
        form = CareLogForm(request.POST)  
        if form.is_valid():  
            carelog = form.save(commit=False)  
            carelog.plant_name = plant  
            carelog.save() 
            return redirect(f'/plants/{plant_id}/logs/')
    form = CareLogForm()
    return render(request, 'carelog_form.html', {'form': form})
@login_required
def carelog_list(request, plant_id):
    plant = Plant.objects.get(id=plant_id, owner=request.user)  
    carelog = plant.care_logs.all().order_by('-care_date', '-id')
    return render(request, 'carelog_list.html', {'plant': plant, 'carelog': carelog})
@login_required
def carelog_update(request, plant_id, log_id):
    carelog = CareLog.objects.get(id=log_id, plant_name_id=plant_id, plant_name__owner=request.user)
    if request.method == 'POST':
        form = CareLogForm(request.POST, instance=carelog)  
        if form.is_valid(): 
            carelog = form.save()  
            return redirect(f'/plants/{plant_id}/logs/')
    form = CareLogForm(instance=carelog)  
    return render(request, 'carelog_form.html', {'form': form})
@login_required
def delete_carelog(request, plant_id, log_id):
    carelog = CareLog.objects.get(id=log_id, plant_name_id=plant_id, plant_name__owner=request.user)
    carelog.delete()
    return redirect(f'/plants/{plant_id}/logs/')

@login_required
def reminder_create(request, plant_id):
    plant = Plant.objects.get(id=plant_id, owner=request.user)  
    if request.method == 'POST':
        form = ReminderForm(request.POST)  
        if form.is_valid():  
            reminder = form.save(commit=False)  
            reminder.plant_rem = plant  
            reminder.save() 
            return redirect(f'/plants/{plant_id}/reminders')
    form = ReminderForm()
    return render(request, 'reminder_form.html', {'form': form})
@login_required
def reminder_list(request, plant_id):
    plant = Plant.objects.get(id=plant_id, owner=request.user)  
    reminder = plant.reminders.all().order_by('is_completed', 'rem_date')
    return render(request, 'reminder_list.html', {'plant': plant, 'reminder': reminder})
@login_required
def reminder_complete(request, plant_id, reminder_id):
    reminder = Reminder.objects.get(id=reminder_id, plant_rem_id=plant_id, plant_rem__owner=request.user)
    if request.method == 'POST'and not reminder.is_completed:
        reminder.is_completed = True
        reminder.save()
        CareLog.objects.create(
            plant_name=reminder.plant_rem,
            care_type=reminder.rem_care_type,
            care_date=timezone.now(),
            log_notes=reminder.rem_notes,
        )
    return redirect(f'/plants/{plant_id}/reminders/')
@login_required
def reminder_update(request, plant_id, reminder_id):
    reminder = Reminder.objects.get(id=reminder_id, plant_rem_id=plant_id, plant_rem__owner=request.user)
    if request.method == 'POST':
        form = ReminderUpdateForm(request.POST, instance=reminder)  
        if form.is_valid(): 
            reminder = form.save()  
            return redirect(f'/plants/{plant_id}/reminders/')
    form = ReminderUpdateForm(instance=reminder)  
    return render(request, 'reminder_form.html', {'form': form})
@login_required
def delete_reminder(request, plant_id, reminder_id):
    reminder = Reminder.objects.get(id=reminder_id, plant_rem_id=plant_id, plant_rem__owner=request.user)
    reminder.delete()
    return redirect(f'/plants/{plant_id}/reminders/')
@login_required
def upcoming_reminders(request):
    now = timezone.now()
    reminder = Reminder.objects.filter(plant_rem__owner=request.user,is_completed=False).order_by('rem_date')
    overdue = reminder.filter(rem_date__gte=now)
    return render(request, 'upcoming_reminders.html', {'reminder': overdue})

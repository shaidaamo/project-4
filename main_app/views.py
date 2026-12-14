from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Plant, Reminder, CareLog
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from .forms import PlantForm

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
    return render(request, 'dashboard.html')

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
class PlantDetailView(DetailView):
    model = Plant
    template_name = 'plant_details.html'
    context_object_name = 'plant'
    pk_url_kwarg = 'plant_id'    
class PlantUpdateView(UpdateView):
    model = Plant
    template_name = 'plant_form.html'
    form_class = PlantForm
    success_url = "/plants/"
    pk_url_kwarg = 'plant_id' 

class PlantDeleteView(DeleteView):
    model= Plant
    success_url='/plants/'
    pk_url_kwarg='plant_id'    
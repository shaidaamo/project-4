# from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup),
    path('dashboard/', views.dashboard),

    path('reminders/', views.upcoming_reminders),
    path('plants/create/', views.PlantCreate.as_view()),
    path('plants/', views.PlantsListView.as_view()),
    path('plants/<int:plant_id>', views.PlantDetailView.as_view()),
    path('plants/<int:plant_id>/edit/', views.PlantUpdateView.as_view()),
    path('plants/<int:plant_id>/delete/', views.PlantDeleteView.as_view()),
    path('plants/<int:plant_id>/logs/create', views.carelog_create),
    path('plants/<int:plant_id>/logs/', views.carelog_list),
    path('plants/<int:plant_id>/logs/<int:log_id>/edit', views.carelog_update),
    path('plants/<int:plant_id>/logs/<int:log_id>/delete/', views.delete_carelog),
    path('plants/<int:plant_id>/reminders/create/', views.reminder_create),
    path('plants/<int:plant_id>/reminders/', views.reminder_list),
    path('plants/<int:plant_id>/reminders/<int:reminder_id>/complete/', views.reminder_complete),
    path('plants/<int:plant_id>/reminders/<int:reminder_id>/edit/', views.reminder_update),
    path('plants/<int:plant_id>/reminders/<int:reminder_id>/delete/', views.delete_reminder),
]

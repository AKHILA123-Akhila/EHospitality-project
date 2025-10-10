from django.urls import path
from . import views

app_name = 'doctor'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),  # Doctor dashboard
    path('patients/', views.patient_list, name='patient_list'),  # View all patients
    path('appointments/', views.appointment_schedule, name='appointment_schedule'),  # View schedule
    path('prescribe/', views.prescribe_medication, name='prescribe_medication'),  # E-prescribing
    path('register/', views.register_doctor, name='register_doctor'),  # Register new doctor
    path('book/', views.book_appointment, name='book_appointment'),  # Book new appointment
]

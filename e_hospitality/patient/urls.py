# patient/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_patient, name='register_patient'),
    path('appointments/book/', views.book_appointment, name='book_appointment'),
    path('medical-records/add/', views.add_medical_record, name='add_medical_record'),
    path('billing/', views.view_billing, name='view_billing'),
    path('resources/', views.health_resources, name='health_resources'),
]

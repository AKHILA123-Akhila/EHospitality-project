from django.urls import path
from . import views

urlpatterns = [
    # 📊 Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # 👥 User Management
    path('users/', views.view_users, name='view_users'),
    path('users/edit/<int:user_id>/', views.edit_user, name='edit_user'),
    path('users/delete/<int:user_id>/', views.delete_user, name='delete_user'),
    path('users/create-multiple/', views.create_users, name='create_users'),

    # 🏥 Facility Management
    path('facility/', views.manage_facility, name='manage_facility'),
    path('facilities/edit/<int:id>/', views.edit_facility, name='edit_facility'),
    path('facilities/<int:facility_id>/resources/', views.view_facility_resources, name='view_facility_resources'),
    path('facilities/<int:facility_id>/assign-doctors/', views.assign_doctors, name='assign_doctors'),

    # 📅 Appointment Management
    path('appointments/', views.manage_appointments, name='manage_appointment'),
    path('appointments/book/', views.book_appointment, name='book_appointment'),
    path('appointments/edit/<int:appointment_id>/', views.edit_appointment, name='edit_appointment'),
    path('appointments/delete/<int:appointment_id>/', views.delete_appointment, name='delete_appointment'),
]

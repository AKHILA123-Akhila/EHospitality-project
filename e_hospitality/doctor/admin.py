from django.contrib import admin
from .models import Doctor, Appointment, Prescription, DrugInteraction

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'email', 'phone')
    search_fields = ('name', 'specialization')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient', 'date', 'time')
    search_fields = ('doctor__name', 'patient__user__username')


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient', 'date', 'pharmacy_name')
    search_fields = ('doctor__name', 'patient__user__username', 'medications')


@admin.register(DrugInteraction)
class DrugInteractionAdmin(admin.ModelAdmin):
    list_display = ('drug_a', 'drug_b', 'warning')
    search_fields = ('drug_a', 'drug_b')

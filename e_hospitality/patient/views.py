from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.db import IntegrityError
from .forms import (
    PatientRegistrationForm, AppointmentForm,
    MedicalRecordForm, BillingForm, HealthResourceForm
)
from .models import Patient, Appointment, MedicalRecord, Billing, HealthResource

User = get_user_model()

def register_patient(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            phone = form.cleaned_data['phone']
            name = form.cleaned_data['name']

            # Check for duplicate username (phone)
            if User.objects.filter(username=phone).exists():
                form.add_error('phone', 'This phone number is already registered.')
            else:
                try:
                    user = User.objects.create_user(
                        username=phone,
                        first_name=name,
                        password='defaultpassword123'  # You can customize this
                    )
                    patient = form.save(commit=False)
                    patient.user = user
                    patient.save()
                    return redirect('dashboard')  # Redirect after successful registration
                except IntegrityError:
                    form.add_error(None, 'An error occurred while creating the user.')
    else:
        form = PatientRegistrationForm()
    return render(request, 'patient/register.html', {'form': form})


@login_required
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = get_object_or_404(Patient, user=request.user)
            appointment.save()
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    return render(request, 'patient/book_appointment.html', {'form': form})


@login_required
def add_medical_record(request):
    if request.method == 'POST':
        form = MedicalRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.patient = get_object_or_404(Patient, user=request.user)
            record.save()
            return redirect('medical_history')
    else:
        form = MedicalRecordForm()
    return render(request, 'patient/add_record.html', {'form': form})


@login_required
def view_billing(request):
    patient = get_object_or_404(Patient, user=request.user)
    bills = Billing.objects.filter(patient=patient)
    return render(request, 'patient/billing.html', {'bills': bills})


@login_required
def health_resources(request):
    resources = HealthResource.objects.all().order_by('-published_date')
    return render(request, 'patient/resources.html', {'resources': resources})

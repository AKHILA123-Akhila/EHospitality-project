from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor, Appointment, Prescription, DrugInteraction
from patient.models import Patient
from .forms import AppointmentForm, PrescriptionForm, DoctorForm

# 🏠 Homepage
def home_page(request):
    return render(request, 'home.html')

# 👨‍⚕️ Doctor Dashboard
from django.contrib.auth.decorators import login_required

def dashboard(request):
    doctors = Doctor.objects.all()
    appointments = Appointment.objects.select_related('doctor', 'patient')
    prescriptions = Prescription.objects.all()
    patients = Patient.objects.all()

    return render(request, 'doctor/dashboard.html', {
        'doctors': doctors,
        'appointments': appointments,
        'prescriptions': prescriptions,
        'patients': patients,
        'doctor_count': doctors.count(),
        'appointment_count': appointments.count(),
        'prescription_count': prescriptions.count(),
        'patient_count': patients.count()
    })




# ➕ Register Doctor
def register_doctor(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('doctor:dashboard')
    return render(request, 'doctor/register.html', {'form': form})

# 📋 Patient Management with Search
def patient_list(request):
    query = request.GET.get('q')
    patients = Patient.objects.all()
    if query:
        patients = patients.filter(name__icontains=query)
    return render(request, 'doctor/patient_list.html', {'patients': patients})

# 📅 Appointment Schedule with Search
def appointment_schedule(request):
    query = request.GET.get('q')
    appointments = Appointment.objects.select_related('patient', 'doctor')
    if query:
        appointments = appointments.filter(patient__name__icontains=query)
    return render(request, 'doctor/appointment_schedule.html', {'appointments': appointments})

# 💊 E-Prescribing with Drug Interaction Alerts
def prescribe_medication(request):
    form = PrescriptionForm(request.POST or None)
    interaction_warnings = []

    if form.is_valid():
        # Extract and normalize medication list
        meds = form.cleaned_data['medications'].split(',')
        meds = [m.strip().lower() for m in meds]

        # Check for interactions
        for i in range(len(meds)):
            for j in range(i + 1, len(meds)):
                interaction = DrugInteraction.objects.filter(
                    drug_a__iexact=meds[i], drug_b__iexact=meds[j]
                ).first()
                if interaction:
                    interaction_warnings.append(interaction.warning)

        form.save()
        return redirect('doctor:dashboard')

    return render(request, 'doctor/prescribe_medication.html', {
        'form': form,
        'interaction_warnings': interaction_warnings
    })

# ➕ Book Appointment
def book_appointment(request):
    form = AppointmentForm(request.POST or None)
    if form.is_valid():
        form.save()  # ✅ This line must be present
        return redirect('doctor:appointment_schedule')
    return render(request, 'doctor/book_appointment.html', {'form': form})

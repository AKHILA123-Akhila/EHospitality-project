from django import forms
from .models import Patient, Appointment, MedicalRecord, Billing, HealthResource

class PatientRegistrationForm(forms.ModelForm):
    name = forms.CharField(max_length=100, label="Name")

    class Meta:
        model = Patient
        fields = ['dob', 'gender', 'phone', 'address']

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['doctor', 'date', 'time', 'status']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }

class MedicalRecordForm(forms.ModelForm):
    class Meta:
        model = MedicalRecord
        fields = ['diagnosis', 'medications', 'allergies', 'treatment_notes']

class BillingForm(forms.ModelForm):
    class Meta:
        model = Billing
        fields = ['amount', 'description', 'is_paid', 'insurance_provider']

class HealthResourceForm(forms.ModelForm):
    class Meta:
        model = HealthResource
        fields = ['title', 'content', 'category']

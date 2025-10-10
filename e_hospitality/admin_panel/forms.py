from django import forms
from .models import User, Facility, Appointment, AppointmentSlot

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'is_active', 'is_staff']
        labels = {
            'username': 'Username',
            'email': 'Email Address',
            'role': 'User Role',
            'is_active': 'Active',
            'is_staff': 'Staff Status',
        }
        help_texts = {
            'role': 'Choose the role for this user (admin, doctor, patient, staff).',
        }
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'e.g., dr.john'}),
            'email': forms.EmailInput(attrs={'placeholder': 'e.g., john@example.com'}),
        }

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['doctor', 'patient', 'date', 'time', 'department', 'status']
        labels = {
            'doctor': 'Doctor',
            'patient': 'Patient',
            'date': 'Date',
            'time': 'Time',
            'department': 'Department',
            'status': 'Status',
        }
        widgets = {
            'date': forms.SelectDateWidget(),
            'time': forms.TimeInput(format='%H:%M', attrs={'placeholder': 'HH:MM'}),
        }

class FacilityForm(forms.ModelForm):
    class Meta:
        model = Facility
        fields = '__all__'
        labels = {
            'name': 'Facility Name',
            'department': 'Department',
            'location': 'Location',
            'resources': 'Available Resources',
        }
        help_texts = {
            'name': 'Enter the name of the facility or clinic.',
            'department': 'Specify the medical department (e.g., Cardiology).',
            'location': 'Mention the city or area where the facility is located.',
            'resources': 'List available equipment, beds, or other resources.',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g., Sunrise Hospital'}),
            'department': forms.TextInput(attrs={'placeholder': 'e.g., Neurology'}),
            'location': forms.TextInput(attrs={'placeholder': 'e.g., Kochi'}),
            'resources': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'e.g., 5 beds, 2 ventilators, 1 ECG machine'
            }),
        }

class AppointmentSlotForm(forms.ModelForm):
    class Meta:
        model = AppointmentSlot
        fields = '__all__'
        labels = {
            'doctor': 'Doctor',
            'date': 'Date',
            'time': 'Time',
            'is_available': 'Available',
        }
        help_texts = {
            'doctor': 'Select the doctor for this appointment slot.',
            'date': 'Choose the date for availability.',
            'time': 'Specify the time for the appointment slot.',
            'is_available': 'Mark whether this slot is currently available.',
        }
        widgets = {
            'date': forms.SelectDateWidget(),
            'time': forms.TimeInput(format='%H:%M', attrs={'placeholder': 'HH:MM'}),
        }

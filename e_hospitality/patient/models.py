# patient/models.py
from django.db import models
from admin_panel.models import User  # your custom user model

class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    dob = models.DateField()
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=15)
    address = models.TextField()


    def __str__(self):
        return self.user.username
# patient/models.py
from doctor.models import Doctor

class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patient_appointments')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='patient_appointments')
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=[
        ('Scheduled', 'Scheduled'),
        ('Rescheduled', 'Rescheduled'),
        ('Cancelled', 'Cancelled'),
        ('Completed', 'Completed')
    ])

    def __str__(self):
        return f"{self.patient.user.username} with {self.doctor.user.username} on {self.date}"
class MedicalRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    diagnosis = models.TextField()
    medications = models.TextField()
    allergies = models.TextField(blank=True)
    treatment_notes = models.TextField()
    date_recorded = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Record for {self.patient.user.username} on {self.date_recorded}"
class Billing(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    date_issued = models.DateField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)
    insurance_provider = models.CharField(max_length=100, blank=True)
    emergency_contact = models.CharField(max_length=15, blank=True)
    def __str__(self):
        return f"Bill for {self.patient.user.username} - ₹{self.amount}"
class HealthResource(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.CharField(max_length=100)
    published_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# -------------------------------
# 👥 USER MANAGEMENT
# -------------------------------
class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient', 'Patient'),
        ('staff', 'Staff'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.username} ({self.role})"

# -------------------------------
# 🏥 FACILITY MANAGEMENT
# -------------------------------
class Facility(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    resources = models.TextField(help_text="List of resources available in this department")

    # 🔹 New field to assign doctors to a facility
    assigned_doctors = models.ManyToManyField(
        User,
        limit_choices_to={'role': 'doctor'},
        blank=True,
        related_name='assigned_facilities',
        help_text="Doctors assigned to this facility"
    )

    def __str__(self):
        return f"{self.name} - {self.department}"

# -------------------------------
# 📅 APPOINTMENT MANAGEMENT
# -------------------------------
class Appointment(models.Model):
    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'doctor'},
        related_name='appointments_as_doctor'
    )
    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'patient'},
        related_name='appointments_as_patient'
    )
    date = models.DateField()
    time = models.TimeField()
    department = models.CharField(max_length=100)
    status = models.CharField(max_length=20, choices=[
        ('Scheduled', 'Scheduled'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled')
    ], default='Scheduled')

    def __str__(self):
        return f"Appointment on {self.date} at {self.time} - {self.patient.username} with {self.doctor.username}"

# -------------------------------
# ⏱️ APPOINTMENT SLOT MANAGEMENT
# -------------------------------
class AppointmentSlot(models.Model):
    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'doctor'}
    )
    date = models.DateField()
    time = models.TimeField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.doctor.username} - {self.date} {self.time} ({'Available' if self.is_available else 'Booked'})"

# -------------------------------
# 💊 PRESCRIPTION MANAGEMENT
# -------------------------------
class Prescription(models.Model):
    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'patient'}
    )
    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'doctor'},
        related_name='prescribed_by'
    )
    date = models.DateField(auto_now_add=True)
    notes = models.TextField()
    medications = models.TextField(help_text="Comma-separated list of medications")

    def __str__(self):
        return f"Prescription for {self.patient.username} by {self.doctor.username} on {self.date}"
class Doctor(models.Model):
    name = models.CharField(max_length=100)
    # other fields...

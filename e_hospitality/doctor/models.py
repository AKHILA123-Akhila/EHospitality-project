from patient.models import Patient
from django.db import models



class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    def __str__(self):
        return f"{self.name} ({self.specialization})"


class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='doctor_appointments')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField()
    time = models.TimeField()
    reason = models.TextField()

    def __str__(self):
            return f"{self.patient.user.username} with {self.doctor.name} on {self.date}"


class DrugInteraction(models.Model):
    drug_a = models.CharField(max_length=100)
    drug_b = models.CharField(max_length=100)
    warning = models.TextField()

    def __str__(self):
        return f"{self.drug_a} + {self.drug_b}"
class Prescription(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    date = models.DateField()
    diagnosis = models.TextField()
    medications = models.TextField()
    notes = models.TextField(blank=True)
    pharmacy_name = models.CharField(max_length=100, blank=True)
    pickup_time = models.TimeField(blank=True, null=True)

    def __str__(self):
        return f"Rx for {self.patient.user.username} by {self.doctor.name}"

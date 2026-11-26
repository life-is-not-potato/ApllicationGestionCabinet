from django.db import models
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

from django.db.models import UniqueConstraint

class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmée'
        CANCELED = 'CANCELED', 'Annulée'
    reason = models.TextField()
    prescription = models.FileField(upload_to='prescriptions/', validators=[FileExtensionValidator(allowed_extensions=['pdf'])], blank=True)
    status = models.CharField(choices=Status.choices, default=Status.PENDING)
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey('AccountApp.Doctor', related_name='appointments', on_delete=models.PROTECT)
    patient = models.ForeignKey('AccountApp.Patient', related_name='appointments', on_delete=models.PROTECT)

    class Meta:
        UniqueConstraint(fields=['doctor', 'appointment_date'], name='unique_appointment_date')
        ordering = ['appointment_date']

    def clean(self):
        if self.appointment_date < timezone.localdate():
            raise ValidationError("incorrect date")

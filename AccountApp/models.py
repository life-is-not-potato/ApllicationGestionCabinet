from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError
class User(AbstractUser):
    pass
    class Meta():
        verbose_name_plural = "Users (ALL)"

class Specialty(models.Model):
    name = models.CharField()
    def __str__(self):
        return self.name
    class Meta():
        verbose_name_plural = "Specialties"
    

class Doctor(User):
    license_number = models.CharField(max_length=6,unique=True,validators=[MinLengthValidator(6)])
    phone = models.CharField(max_length=8)
    specialties = models.ManyToManyField(Specialty, related_name='doctors')
    class Meta:
        verbose_name = "Doctor"
        verbose_name_plural = "Doctors"



class Patient(User):
    
    def validate_date(value):
        if value > timezone.localdate():
            raise ValidationError("birthdate too high")
    
    national_id = models.CharField(max_length=8, unique=True, validators=[RegexValidator(regex=r'^\d{8}$')])
    phone = models.CharField(max_length=8,validators=[RegexValidator(regex=r'^\d{8}$')])
    birth_date = models.DateField(validators=[validate_date])

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"





    
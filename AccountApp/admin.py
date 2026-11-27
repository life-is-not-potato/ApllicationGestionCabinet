from django.contrib import admin

from django.contrib.auth.admin import UserAdmin


from .models import User, Doctor, Patient, Specialty

# Register your models here.

@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)
    pass

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'license_number', 'phone', 'first_name', 'last_name')
    list_filter = ('specialties',) 
    search_fields = ('license_number', 'phone', 'first_name', 'last_name')
    ordering = ('last_name',)
    fieldsets = (
        ('compte', {'fields': ('username', 'email', 'password', 'is_active', 'first_name', 'last_name')}),
        ('medecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )
    pass

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'national_id', 'phone', 'birth_date', 'first_name', 'last_name')
    search_fields = ('national_id', 'phone', 'first_name', 'last_name')
    ordering = ('last_name',)
    fieldsets = (
        ('compte', {'fields': ('username', 'email', 'password', 'is_active', 'first_name', 'last_name')}),
        ('patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    pass

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"classes": ("wide",), "fields": ("first_name", "last_name", "email",)}),
    )
    pass    
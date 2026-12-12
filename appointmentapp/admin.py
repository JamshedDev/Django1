from django.contrib import admin

from appointmentapp.models import Doctor, Appointment, Patient

# Register your models here.


@admin.register(Doctor)
class DoctorModel(admin.ModelAdmin):
    list_display = ["name"]


@admin.register(Patient)
class PatientModel(admin.ModelAdmin):
    list_display = ["name"]


@admin.register(Appointment)
class AppointmentModel(admin.ModelAdmin):
    list_display = ["date",'doctor','patient']

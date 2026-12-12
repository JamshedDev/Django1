from django.urls import path
from appointmentapp import views


urlpatterns = [
    path("", views.home_view, name="home"),
    path("doctor/", views.doctor_view, name="doctor"),
    path("appointment/", views.appointment_view, name="appointment"),
    path("patient/", views.patient_view, name="patient"),
    path("doc_appointment/<int:id>", views.doctor_appointment, name="doc_appointment"),
    path(
        "patient_appointment/<int:id>",
        views.patient_appointment,
        name="pat_appointment",
    ),
    path("signup/", views.signup_view, name="signup"),
]

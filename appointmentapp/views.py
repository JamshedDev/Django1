from django.shortcuts import render, redirect
from appointmentapp.models import Doctor, Appointment, Patient
from django.contrib import messages
from appointmentapp.forms import SignupForm, LoginForm
from django.contrib.auth import authenticate
from django.contrib.auth import login, logout


# Create your views here.


def home_view(request):
    return render(request, "home.html")


def doctor_view(request):
    all = Doctor.objects.all()
    # all = Doctor.objects.select_related("appointment")
    query = request.GET.get("q")
    if query:
        all = Doctor.objects.filter(name__icontains=query)
    return render(request, "doctor.html", {"all": all})


def patient_view(request):
    all = Patient.objects.all()
    query = request.GET.get("q")
    if query:
        all = Patient.objects.filter(name__icontains=query)
    return render(request, "patient.html", {"all": all})


def appointment_view(request):
    all = Appointment.objects.order_by("date")
    return render(request, "appointment.html", {"all": all})


def doctor_appointment(request, id):
    doctor = Doctor.objects.get(id=id)
    all = Doctor.objects.prefetch_related("appointment").get(id=id)
    # all = doctor.appointment.all()
    return render(request, "doc_appointment.html", {"all": all, "doctor": doctor})


def patient_appointment(request, id):
    patient = Patient.objects.get(id=id)
    all = patient.appointment.all()
    return render(request, "pat_appointment.html", {"all": all, "patient": patient})


def signup_view(request):
    type = "Sign Up"
    form = SignupForm()
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.save()
            messages.success(request, "User is created Sucessfully...")
            return redirect("home")
        return render(request, "signup.html", {"form": form, "type": type})


def login_view(request):
    type = "Login"
    form = LoginForm()
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username_or_email = form.cleaned_data["username"]
            password = form.cleaned_data["password"]
            user = authenticate(request, username=username_or_email, password=password)
            print("hii")

            if user:
                print("hello")
                login(request, user)
                messages.success(request, "Logged in Sucessfully")
                return redirect("home")

            else:
                messages.warning(request, "Invalid credential...")
                return render(request, "login.html", {"form": form, "type": type})


def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully...")
    return redirect("login")

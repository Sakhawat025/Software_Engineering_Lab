from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .models import CustomUser
from django.contrib.auth.decorators import login_required
from .models import OrgSettings
from .forms import OrgSettingsForm


def index(request):
    return render(request, 'auth/index.html')  # Make sure you have this view defined

# Register View
def sign_up(request):
    if request.method == 'POST':
        # Fetch form data
        first_name = request.POST.get('first')
        last_name = request.POST.get('last')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        
        # Check if email or username exists
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('signup')
        
        if CustomUser.objects.filter(username=email).exists():  # Using email as username
            messages.error(request, "Username already taken.")
            return redirect('signup')
        
        # Create new CustomUser
        user = CustomUser.objects.create_user(username=email, email=email, password=password, first_name=first_name, last_name=last_name, phone=phone)
        

        # Log the user in after successful registration
        login(request, user)
        return redirect('dashboard')  # Redirect to home page or any other page

    return render(request, 'auth/signUp.html')


# Login View
def sign_in(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Authenticate using the email (username is replaced with email)
        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)  # Log the user in
            return redirect('dashboard')  # Redirect to dashboard after successful login
        else:
            messages.error(request, "Invalid email or password.")  # Show error if invalid login

    return render(request, 'auth/signIn.html')


# Logout View
def logout_view(request):
    logout(request)  # Log the user out
    return redirect('sign_in')  # Redirect to login page


# Profile View
@login_required
def dashboard(request):
    settings = OrgSettings.get_solo()
    form = OrgSettingsForm(instance=settings)
    ctx = {
        "form": form,
        "settings": settings,  # detailsGrid দেখানোর জন্য
        "plan": {"name": settings.plan_name, "summary": settings.plan_summary},
    }
    return render(request, "dashboard/dashboard.html", ctx)

def update_profile(request):
    if request.method != "POST":
        return redirect("deshboard")
    settings = OrgSettings.get_solo()
    form = OrgSettingsForm(request.POST, instance=settings)
    if form.is_valid():
        form.save()
        messages.success(request, "Profile updated successfully.")
    else:
        messages.error(request, "Please fix the errors below.")
        return render(request, "dashboard/dashboard.html", {
            "form": form,
            "settings": settings,
            "plan": {"name": settings.plan_name, "summary": settings.plan_summary},
        })
    return redirect("dashboard")



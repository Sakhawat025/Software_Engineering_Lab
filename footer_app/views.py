from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import DSARRequestForm
from .forms import ContactForm

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            obj = form.save()
            messages.success(request, "Thank you! Your message has been sent.")
            return redirect('contact_us')
    else:
        form = ContactForm()
    return render(request, "contactUs.html", {"form": form})

def security_view(request):
    return render(request, 'security.html')

def termsService_view(request):
    return render(request, 'termsService.html')

def privacyPolicy_view(request):
    return render(request, 'privacyPolicy.html')

def cookiePolicy_view(request):
    return render(request, 'cookiePolicy.html')

def gdprComplince_view(request):
    if request.method == 'POST':
        form = DSARRequestForm(request.POST)
        if form.is_valid():
            form.save()  # Save the data into the database
            messages.success(request, 'Your request has been submitted successfully.')
            return redirect('gdpr_compliance')  # Redirect to the GDPR page or another page
    else:
        form = DSARRequestForm()
    
    return render(request, 'gdprComplince.html', {'form': form})

def support_Help_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            obj = form.save()
            messages.success(request, "Thank you! Your message has been sent.")
            return redirect('help_center')
    else:
        form = ContactForm()
    return render(request, "supportHelp.html", {"form": form})
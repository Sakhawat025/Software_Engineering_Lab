from django import forms
from .models import ContactMessage  # Assuming ContactMessage is the model
from .models import DSARRequest

class DSARRequestForm(forms.ModelForm):
    class Meta:
        model = DSARRequest
        fields = ['first_name', 'last_name', 'email', 'country', 'relation', 'request_type', 'details']


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']  # Add fields you want to include in the form
from django import forms
from .models import OrgSettings

class OrgSettingsForm(forms.ModelForm):
    class Meta:
        model = OrgSettings
        fields = [
            "org","industry","currency","timezone","warehouses","workingDays",
            "horizon","lead","service","skus","price","email","phone"
        ]
        widgets = {
            "org": forms.TextInput(attrs={"placeholder":"Acme Distribution Ltd."}),
            "industry": forms.TextInput(attrs={"placeholder":"Retail / Manufacturing / FMCG"}),
            "currency": forms.Select(choices=[("BDT","BDT — Bangladeshi Taka"),("USD","USD — US Dollar"),("INR","INR — Indian Rupee"),("EUR","EUR — Euro")]),
            "timezone": forms.Select(choices=[("Asia/Dhaka","Asia/Dhaka"),("UTC","UTC"),("Asia/Kolkata","Asia/Kolkata"),("Asia/Karachi","Asia/Karachi")]),
            "warehouses": forms.TextInput(attrs={"placeholder":"DHK, CTG"}),
            "workingDays": forms.Select(choices=[("Mon–Fri","Mon–Fri"),("Mon–Sat","Mon–Sat"),("Sun–Thu","Sun–Thu")]),
            "horizon": forms.TextInput(attrs={"placeholder":"30 days"}),
            "lead": forms.NumberInput(attrs={"min":0, "step":1, "placeholder":"7"}),
            "service": forms.NumberInput(attrs={"min":50, "max":100, "step":1, "placeholder":"95"}),
            "skus": forms.NumberInput(attrs={"min":0, "step":1, "placeholder":"1200"}),
            "price": forms.NumberInput(attrs={"min":0, "step":"0.01", "placeholder":"18.5"}),
            "email": forms.EmailInput(attrs={"placeholder":"ops@acme.example"}),
            "phone": forms.TextInput(attrs={"placeholder":"+8801XXXXXXXXX"}),
        }

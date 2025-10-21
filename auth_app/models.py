from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)  # Email field should be unique
    phone = models.CharField(max_length=15)  # Adding a phone number field
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    def __str__(self):
        return self.username


class OrgSettings(models.Model):
    singleton_id = models.PositiveSmallIntegerField(default=1, unique=True, editable=False)

    org = models.CharField(max_length=200, blank=True)
    industry = models.CharField(max_length=120, blank=True)
    currency = models.CharField(max_length=10, default="BDT")
    timezone = models.CharField(max_length=50, default="Asia/Dhaka")

    warehouses = models.CharField(max_length=300, blank=True, help_text="Comma separated, e.g., DHK, CTG")
    workingDays = models.CharField(max_length=20, default="Mon–Fri")

    horizon = models.CharField(max_length=30, default="30 days")
    lead = models.PositiveIntegerField(default=7)
    service = models.PositiveIntegerField(default=95)  # percent
    skus = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)

    # Pricing plan (সিম্পল কন্টেক্সট দেখানোর জন্য)
    plan_name = models.CharField(max_length=50, default="Free")
    plan_summary = models.CharField(max_length=200, default="Basic features enabled")

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"OrgSettings ({self.org or 'Unnamed'})"

    @classmethod
    def get_solo(cls):
        obj, _ = cls.objects.get_or_create(singleton_id=1)
        return obj

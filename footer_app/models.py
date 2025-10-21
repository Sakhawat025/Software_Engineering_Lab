from django.db import models

class DSARRequest(models.Model):
    ACCESS = 'access'
    RECTIFICATION = 'rectification'
    ERASURE = 'erasure'
    RESTRICTION = 'restriction'
    PORTABILITY = 'portability'
    
    REQUEST_TYPE_CHOICES = [
        (ACCESS, 'Access (copy of my data)'),
        (RECTIFICATION, 'Rectification (fix my data)'),
        (ERASURE, 'Erasure (delete my data)'),
        (RESTRICTION, 'Restriction / Objection'),
        (PORTABILITY, 'Portability (export)'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    country = models.CharField(max_length=100, blank=True, null=True)
    relation = models.CharField(max_length=100, blank=True, null=True)
    request_type = models.CharField(max_length=50, choices=REQUEST_TYPE_CHOICES)
    details = models.TextField(blank=True, null=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.request_type}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    message = models.TextField(max_length=5000)
    created_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(null=True, blank=True)
    is_resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} <{self.email}> — {self.created_at:%Y-%m-%d %H:%M}"
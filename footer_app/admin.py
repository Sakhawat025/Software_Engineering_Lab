from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import ContactMessage
from .models import DSARRequest

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created_at', 'is_resolved')  # Show relevant fields
    search_fields = ('name', 'email', 'message')  # Add search functionality
    list_filter = ('is_resolved',)  # Add filter for resolved messages

@admin.register(DSARRequest)
class DSARRequestAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'request_type', 'submitted_at')
    list_filter = ('request_type',)
    search_fields = ('first_name', 'last_name', 'email', 'request_type')

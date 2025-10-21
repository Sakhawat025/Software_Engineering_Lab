from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser
from .models import OrgSettings

# Register CustomUser model in the admin panel
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username', 'email', 'first_name', 'last_name', 'phone', 'is_staff', 'is_active')  # Customize the fields shown
    list_filter = ('is_staff', 'is_active')  # Optional filter for admin view
    search_fields = ('username', 'email', 'first_name', 'last_name')  # Add search functionality

    # Adding fields to be shown in the form while editing a user
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email', 'phone')}),
        ('Permissions', {'fields': ('is_active', 'is_staff')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'password1', 'password2')}
        ),
    )


class OrgSettingsAdmin(admin.ModelAdmin):
    list_display = ('org', 'industry', 'currency', 'timezone', 'plan_name', 'updated_at')  # Fields to display in the list view
    search_fields = ('org', 'industry', 'currency')  # Fields to search in the admin panel
    readonly_fields = ('singleton_id', 'updated_at')  # Make some fields read-only

admin.site.register(OrgSettings, OrgSettingsAdmin)
# Register CustomUserAdmin
admin.site.register(CustomUser, CustomUserAdmin)

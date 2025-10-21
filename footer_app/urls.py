from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('contact/', views.contact_view, name='contact_us'),
    path('security/', views.security_view, name='security'),
    path('termsService/', views.termsService_view, name='terms_service'),
    path('privacyPolicy/', views.privacyPolicy_view, name='privacy_policy'),
    path('cookiePolicy/', views.cookiePolicy_view, name='cookies'),
    path('gdprComplincer/', views.gdprComplince_view, name='gdpr_compliance'),
    path('support/', views.support_Help_view, name='help_center'),
]
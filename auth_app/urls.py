from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),
    path('logIn/', views.sign_in, name='sign_in'),  # Sign In page
    path('signUp/', views.sign_up, name='sign_up'),  # Sign Up page
    path('dashboard/', views.dashboard, name='dashboard'),  # Dashboard page after sign-in
    path('logout/', views.logout_view, name='logout'),  # Logout functionality
    path('updateProfile/', views.update_profile, name='update_Profile'),  # Logout functionality
]

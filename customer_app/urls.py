from django.urls import path
from . import views

urlpatterns = [
    path('UC/', views.userCommunity_view, name='userCommunity'),
    path('CS/', views.customerStories_view, name='customerStories'),
]
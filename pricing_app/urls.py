from django.urls import path
from . import views

app_name = 'pricing_app'

urlpatterns = [
    path('pricing/', views.pricing_view, name='pricing_plan'),
]
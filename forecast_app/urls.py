# urls.py
from django.urls import path
from . import views

app_name = 'forecast'

urlpatterns = [
    path("forecast/", views.forecast_view, name="ai_forecast_page"),
    path("sku/run/", views.run_sku_forecast, name="sku_run"), 
]


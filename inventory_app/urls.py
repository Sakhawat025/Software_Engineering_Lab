from django.urls import path
from . import views

app_name = 'inventory_app'

urlpatterns = [
    path('inventory/', views.inventory_view, name='inventory'),
    path('stockIn/', views.inventory_stock_in_view, name='stock_in'),
    path('stockOut/', views.inventory_stock_out_view, name='stock_out'),
    path('lowStock/', views.inventory_low_stock_alerts_view, name='low_stock_alerts'),
]
from django.urls import path
from . import views

app_name = 'products_app'

urlpatterns = [
    path('products/', views.products_view, name='products'),
    path('productsList/', views.product_list_view, name='product_list'),
    path('updateProduct/', views.update_product_view, name='update_product'),
    path('bulk-delete/', views.bulk_delete_products, name='bulk_delete'),
]

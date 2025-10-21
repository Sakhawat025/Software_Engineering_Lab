from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Product
from .forms import ProductForm
from django.db.models import Q

def products_view(request):
    return render(request, 'products.html')


def product_list_view(request):
    query = request.GET.get('q', '')
    products = Product.objects.all()
    if query:
        # Filter by SKU or Name
        products = products.filter(
            Q(sku__icontains=query) | Q(name__icontains=query)
        )
    return render(request, 'productList.html', {
        'products': products,
        'query': query
    })


def update_product_view(request):
    form = ProductForm(request.POST or None)
    
    # Search functionality
    query = request.GET.get('q', '')
    products = Product.objects.all()
    if query:
        products = products.filter(Q(sku__icontains=query) | Q(name__icontains=query))
    
    # Handle Add / Update
    if request.method == 'POST':
        sku = request.POST.get('sku')
        try:
            product = Product.objects.get(sku=sku)
            form = ProductForm(request.POST, instance=product)
        except Product.DoesNotExist:
            form = ProductForm(request.POST)
        
        if form.is_valid():
            form.save()
            messages.success(request, "Product saved successfully!")
            # clear form after save
            form = ProductForm()
        else:
            messages.error(request, "Please correct the errors below.")
    
    return render(request, 'updateProduct.html', {
        'form': form,
        'products': products,
        'query': query,
    })

# Optional: Bulk delete
def bulk_delete_products(request):
    if request.method == "POST":
        ids = request.POST.getlist('ids')
        Product.objects.filter(id__in=ids).delete()
        messages.success(request, "Selected products deleted successfully!")
    return redirect('products_app:update_product')
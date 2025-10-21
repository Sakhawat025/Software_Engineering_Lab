from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import StockInForm,StockOutForm
from .models import StockIn,StockOut

def inventory_view(request):
    return render(request, 'inventory.html')

def inventory_stock_in_view(request):
    if request.method == 'POST':
        form = StockInForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Stock-in data successfully saved!")
            return redirect('inventory_app:stock_in')  # use namespace if you have one
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        # Pre-fill with demo values if you want
        demo_values = {
            'sku': 'SKU-1001',
            'name': 'Wireless Mouse',
            'quantity': 50,
            'unit_cost': 15.99,
            'warehouse': 'DHK',
            'reference': 'GRN-001',
            'date_received': '2025-09-28',
        }
        form = StockInForm(initial=demo_values)

    stockin_list = StockIn.objects.all()  # for displaying in Draft table
    return render(request, 'stockIn.html', {
        'form': form,
        'stockin_list': stockin_list
    })


def inventory_stock_out_view(request):
    # Initialize form
    form = StockOutForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            try:
                form.save()  # Automatically decrements StockIn.quantity
                messages.success(request, "Stock issued successfully!")
            except ValueError as e:
                messages.error(request, str(e))
        else:
            messages.error(request, "Please correct the errors below.")

    # Get updated stock list for table
    stockin_list = StockIn.objects.all()

    return render(request, 'stockOut.html', {
        'form': form,
        'stockin_list': stockin_list
    })


def inventory_low_stock_alerts_view(request):
    # Default threshold
    threshold = 5

    if request.method == 'POST':
        # Get threshold from input
        try:
            threshold = int(request.POST.get('threshold', 5))
        except ValueError:
            threshold = 5

    # Filter stock items below threshold
    low_stock_items = StockIn.objects.filter(quantity__lte=threshold)

    return render(request, 'lowStockAlerts.html', {
        'low_stock_items': low_stock_items,
        'threshold': threshold
    })
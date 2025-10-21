# apps/inventory_app/forms.py
from django import forms
from .models import StockIn, StockOut

class StockInForm(forms.ModelForm):
    class Meta:
        model = StockIn
        fields = ['sku', 'name', 'quantity', 'unit_cost', 'warehouse', 'reference', 'date_received']

    # Optional: Custom validation for fields if necessary
    def clean_sku(self):
        sku = self.cleaned_data.get('sku')
        if not sku:
            raise forms.ValidationError("SKU is required")
        return sku


class StockOutForm(forms.ModelForm):
    class Meta:
        model = StockOut
        fields = ['stock_in', 'quantity', 'warehouse', 'reason']

    def clean_quantity(self):
        qty = self.cleaned_data.get('quantity')
        stock = self.cleaned_data.get('stock_in')
        if stock and qty > stock.quantity:
            raise forms.ValidationError("Quantity exceeds available stock.")
        return qty
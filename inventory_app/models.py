# apps/inventory_app/models.py
from django.db import models

class StockIn(models.Model):
    sku = models.CharField(max_length=100)
    name = models.CharField(max_length=255, blank=True, null=True)
    quantity = models.PositiveIntegerField(default=1)
    unit_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    warehouse = models.CharField(max_length=100)
    reference = models.CharField(max_length=100, blank=True, null=True)
    date_received = models.DateField()
    total_cost = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def save(self, *args, **kwargs):
        self.total_cost = self.quantity * self.unit_cost
        super(StockIn, self).save(*args, **kwargs)

    def __str__(self):
        return f"StockIn - {self.sku}"


class StockOut(models.Model):
    stock_in = models.ForeignKey(StockIn, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    warehouse = models.CharField(max_length=100)
    reason = models.CharField(max_length=255)
    date_issued = models.DateField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Deduct stock from StockIn
        if self.stock_in.quantity >= self.quantity:
            self.stock_in.quantity -= self.quantity
            self.stock_in.save()
        else:
            raise ValueError("Not enough stock to issue.")
        super().save(*args, **kwargs)
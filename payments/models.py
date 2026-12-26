from django.db.models import CASCADE
from django.db import models
from orders.models import Orders

# Create your models here.

class Payments(models.Model):
    order = models.OneToOneField(Orders, on_delete=CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default="SUCCESS")
    paid_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for order {self.order.id} {self.status}"
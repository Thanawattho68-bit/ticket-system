from django.db.models import CASCADE
from django.db import models
from events.models import Event

# Create your models here.

class Orders(models.Model):
    event = models.ForeignKey(Event, on_delete=CASCADE)
    customer_email = models.EmailField()
    quantity = models.PositiveIntegerField()
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def _str_(self):
        return f"Order {self.id} - {self.customer_email}"
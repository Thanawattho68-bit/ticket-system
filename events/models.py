from django.db import models

# Create your models here.

class Event(models.Model):
    title = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    available_ticket = models.PositiveIntegerField(default=100)

    def __str__(self):
        return self.title
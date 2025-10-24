from django.db import models

from applications.security.models import User


class Destination(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Reservation(models.Model):
    TRAVEL_STATUS_CHOICES = [
        ('PEND', 'Pendiente'),
        ('RESV', 'Reservada'),
        ('CANC', 'Cancelada'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservas')
    destination = models.ForeignKey(Destination, on_delete=models.PROTECT)
    travel_date = models.DateField()
    travel_status = models.CharField(max_length=4, choices=TRAVEL_STATUS_CHOICES, default='PEND')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
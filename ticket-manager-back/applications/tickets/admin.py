from django.contrib import admin

from applications.tickets.models import Reservation, Destination

admin.site.register(Reservation)
admin.site.register(Destination)

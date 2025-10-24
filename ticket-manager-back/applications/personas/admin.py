from django.contrib import admin

from applications.personas.models import Person, Department

admin.site.register(Person)
admin.site.register(Department)
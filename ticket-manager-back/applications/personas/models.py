from auditlog.registry import auditlog
from django.db import models

from applications.core.enumerators import BASIC_STATUS_CHOICES
from applications.general.models import Company


class Person(models.Model):
    name = models.CharField(max_length=100)
    second_name = models.CharField(max_length=100, null=True)
    last_name = models.CharField(max_length=100, null=True)
    second_last_name = models.CharField(max_length=100, null=True)
    address = models.CharField(max_length=100, null=True)
    email = models.EmailField(max_length=30, null=True)
    birth_date = models.DateField(null=True)
    state = models.CharField(max_length=3, choices=BASIC_STATUS_CHOICES, default='ACT')
    created_date = models.DateTimeField(auto_now_add=True)
    changed_date = models.DateTimeField(auto_now=True)

class Department(models.Model):
    name = models.CharField(max_length=100)
    persons = models.ManyToManyField(Person ,blank=True)


auditlog.register(Person)
auditlog.register(Department, m2m_fields={"persons"})



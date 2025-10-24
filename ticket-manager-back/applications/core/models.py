from django.db import models

from applications.core.enumerators import BASIC_STATUS_CHOICES


class CoreModel(models.Model):
    status = models.CharField(max_length=3, choices=BASIC_STATUS_CHOICES, default='ACT')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    deleted = models.BooleanField(default=False)

    class Meta:
        abstract = True

from django.db import models
# from django.db.models import Q


class GeneralManager(models.Manager):

    def all_match(self, condition):
        # if not isinstance(condition, Q):
        #     raise TypeError('condition must be a Q instance')
        return not self.exclude(condition).exists()

    def any_match(self, condition):
        # if not isinstance(condition, Q):
        #     raise TypeError('condition must be a Q instance')
        return self.filter(condition).exists()

    # def get_queryset(self):
    #     return self.filter(deleted=False).order_by('-created_date')
    #
    # def all(self):
    #     return self.get_queryset().all()

import datetime

from django.db.models import Q, Sum, Avg
from django.db.models.functions.math import Abs

from applications.core.managers import GeneralManager


class ProductManager(GeneralManager):

    def filter_by_code_and_name(self, kword):
        return self.filter(
            Q(code__icontains=kword) |
            Q(name__icontains=kword)
        ).order_by('name').distinct()

    def filter_by_code_and_name_date(self, kword):
        return self.filter(
            (Q(code__icontains=kword) | Q(name__icontains=kword))
            & Q(pub_date__lte=datetime.datetime.now())
        ).order_by('name').distinct()

    def get_max_stock(self):
        return self.aggregate(kword=Abs(Avg('stock') - Sum('stock'))).get('kword', 0)

    def get_sum(self):
        return self.aggregate(suma=Sum('stock')).get('suma')

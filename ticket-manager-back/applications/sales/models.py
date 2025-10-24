import decimal

from django.db import models

from applications.core.enumerators import CLIENT_KIND_CHOICES
from applications.general.models import Company
from applications.personas.models import Person
from applications.sales.managers import ProductManager


class Customer(Person):
    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name='customers')
    kind = models.CharField(max_length=3, null=True, choices=CLIENT_KIND_CHOICES, default='STA')


class ProductCategory(models.Model):
    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name='product_categories')
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=100, unique=True)
    description = models.TextField(max_length=400, null=True)
    created_date = models.DateTimeField(auto_now_add=True)
    changed_date = models.DateTimeField(auto_now=True)


class Product(models.Model):
    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name='products')
    category = models.ForeignKey(ProductCategory, on_delete=models.PROTECT, related_name='products')
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=100, unique=True)
    description = models.TextField(max_length=400, null=True)
    price = models.DecimalField(max_digits=5, decimal_places=2, null=True)
    stock = models.PositiveIntegerField(default=0)
    created_date = models.DateTimeField(auto_now_add=True)
    changed_date = models.DateTimeField(auto_now=True)
    objects = ProductManager()


class Receipt(models.Model):
    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name='receipts')
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name='receipts')
    code = models.CharField(max_length=100, unique=True)
    created_date = models.DateTimeField(auto_now_add=True)
    changed_date = models.DateTimeField(auto_now=True)
    total = models.DecimalField(max_digits=5, decimal_places=2, null=True)
    payment_method = models.CharField(max_length=3, null=True)
    voucher = models.CharField(max_length=20, null=True)

    @property
    def total_iva(self):
        return self.total * decimal.Decimal(1.12)


class ReceiptDetail(models.Model):
    receipt = models.ForeignKey(Receipt, on_delete=models.PROTECT, related_name='details')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='receipt_details')
    amount = models.PositiveIntegerField(null=True)
    price = models.DecimalField(max_digits=5, decimal_places=2, null=True)
    margin = models.DecimalField(max_digits=5, decimal_places=2, null=True)

    @property
    def total_price(self):
        if self.margin == 0 or self.margin is None:
            return self.price
        return self.price + self.price * self.margin

    @property
    def expensive_boolean(self):
        if self.total_price > 500:
            return True
        return False

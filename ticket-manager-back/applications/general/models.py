from auditlog.models import AuditlogHistoryField
from auditlog.registry import auditlog
from django.db import models

from applications.core.enumerators import INVENTORY_STATUS_CHOICES, DEPARTMENTS_CHOICES
from applications.core.models import CoreModel


class Company(CoreModel):
    ruc = models.CharField(max_length=30, unique=True)
    email = models.EmailField(unique=True)
    company_name = models.CharField(max_length=100, unique=True)
    address = models.CharField(max_length=100, blank=True, default='')

    class Meta:
        db_table = 'gen_company'

    def __str__(self):
        return f'Company = {{{self.id} - {self.company_name}}}'

class ServerMail(CoreModel):
    company = models.ForeignKey(Company, on_delete=models.PROTECT)
    code = models.CharField(max_length=10)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    server = models.CharField(max_length=100)
    smtp_port = models.CharField(max_length=10)

    class Meta:
        db_table = 'gen_server_mail'
        unique_together = ['company', 'code']

    def __str__(self):
        return f'Company = {{{self.id} - {self.company} - {self.code} - {self.name}}}'


class ProductCategory(CoreModel):
    code = models.CharField(max_length=10)
    company = models.ForeignKey(Company, on_delete=models.PROTECT)
    name = models.CharField(max_length=100)
    class Meta:
        db_table = 'gen_product_category'
        unique_together = ['company', 'code']

class Product(CoreModel):
    from applications.document.models import Document
    code = models.CharField(max_length=10)
    company = models.ForeignKey(Company, on_delete=models.PROTECT)
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ForeignKey(Document, on_delete=models.PROTECT)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    category = models.ForeignKey(ProductCategory, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    inventoryStatus = models.CharField(max_length=3, choices=INVENTORY_STATUS_CHOICES, default='INS')

class Employee(CoreModel):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    address = models.TextField()
    salary = models.DecimalField(decimal_places=2, max_digits=10)
    department = models.CharField(max_length=3, choices=DEPARTMENTS_CHOICES)
    joining_date = models.DateTimeField()


auditlog.register(Employee)
auditlog.register(ProductCategory)
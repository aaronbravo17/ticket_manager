from django.contrib import admin

from applications.general.models import Company, ServerMail, ProductCategory, Product, Employee

admin.site.register(Company)
admin.site.register(ServerMail)
admin.site.register(ProductCategory)
admin.site.register(Product)
admin.site.register(Employee)
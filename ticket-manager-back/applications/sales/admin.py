from django.contrib import admin

from applications.sales.models import Product, ProductCategory, Receipt, ReceiptDetail, Customer

admin.site.register(Product)
admin.site.register(ProductCategory)
admin.site.register(Receipt)
admin.site.register(ReceiptDetail)
admin.site.register(Customer)
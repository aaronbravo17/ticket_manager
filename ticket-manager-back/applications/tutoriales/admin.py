from django.contrib import admin

from applications.tutoriales.models import Blog, Author, Entry

admin.site.register(Blog)
admin.site.register(Author)
admin.site.register(Entry)
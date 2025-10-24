"""
URL configuration for base project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from base.views import Custom404View

urlpatterns = [
    path('', Custom404View.as_view(), name='404'),
    path('admin/', admin.site.urls),
    path('security/', include('applications.security.urls'), name='security'),
    path('general/', include('applications.general.urls'), name='general'),
    path('sales/', include('applications.sales.urls'), name='sales'),
    path('document/', include('applications.document.urls'), name='document'),
    path('core/', include('applications.core.urls'), name='document'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

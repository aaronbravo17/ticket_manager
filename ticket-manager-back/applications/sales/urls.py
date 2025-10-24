from django.urls import path, include

from applications.general.views import ListViewActCompanies
from applications.sales.views import ProductByCodeOrNameListView

app_name = 'sales'
urlpatterns = [
    # path(r'companies/', CompaniesListView.as_view(), name='companies_list_view'),
    path(r'search_products_by_code_or_name/', ProductByCodeOrNameListView.as_view(), name='products_by_code_or_name_list'),
    path('routers/', include('applications.sales.routers'), ),
]

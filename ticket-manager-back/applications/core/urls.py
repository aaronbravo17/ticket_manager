from django.urls import path, include

from applications.general.views import SendEmployeeMailsView

app_name = 'core'
urlpatterns = [
    # path(r'companies/', CompaniesListView.as_view(), name='companies_list_view'),
    path('routers/', include('applications.core.routers'), ),
    # path(r'send_employee_mails/', SendEmployeeMailsView.as_view(), name='send_employee_mails'),
]

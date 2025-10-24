from django.urls import path, include

from applications.general.views import SendEmployeeMailsView, CreateEmployeeView

app_name = 'general'
urlpatterns = [
    # path(r'companies/', CompaniesListView.as_view(), name='companies_list_view'),
    path('routers/', include('applications.general.routers'), ),
    path(r'send_employee_mails/', SendEmployeeMailsView.as_view(), name='send_employee_mails'),
    path(r'create_employees/', CreateEmployeeView.as_view(), name='send_employee_mails'),
]

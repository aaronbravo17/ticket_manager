from rest_framework.routers import DefaultRouter

from applications.general.view_sets import EmployeeViewSet, PaginatedEmployeeViewSet
from applications.general.views import ListViewActCompanies

router = DefaultRouter()
router.register(r'companies', ListViewActCompanies, basename='companies_list_view')
router.register(r'employees', EmployeeViewSet, basename='employees_list_view')
router.register(r'paginated-employees', PaginatedEmployeeViewSet, basename='paginated-employees_list_view')
urlpatterns = router.urls

from rest_framework.routers import DefaultRouter

from applications.core.view_sets import GenericFilteredViewSet

router = DefaultRouter()
router.register(r'core', GenericFilteredViewSet, basename='core_list_view')
# router.register(r'employees', EmployeeViewSet, basename='employees_list_view')
# router.register(r'paginated-employees', PaginatedEmployeeViewSet, basename='paginated-employees_list_view')
urlpatterns = router.urls

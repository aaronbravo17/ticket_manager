from rest_framework.routers import DefaultRouter

from applications.general.views import ListViewActCompanies

router = DefaultRouter()
# router.register(r'companies', CompaniesListView, basename='companies_list_view')
urlpatterns = router.urls

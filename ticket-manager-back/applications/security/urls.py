from django.urls import path

from applications.security.views import LoginView, UserPassword, ModulesByUser, MenusByModule, \
    FuncionalidadPerfilAcceso, VerifyTokhenAuthentication, LogoutView
from knox import views as knox_views

app_name = 'security'
urlpatterns = [
    path(r'login/', LoginView.as_view(), name='knox_login'),
    path(r'logout/', LogoutView.as_view(), name='knox_logout'),
    path(r'logoutall/', knox_views.LogoutAllView.as_view(), name='knox_logoutall'),
    path(r'resset/', UserPassword.as_view(), name='resset_password'),
    path(r'modules_by_user/', ModulesByUser.as_view(), name='modules_by_user'),
    path(r'menus_by_module/', MenusByModule.as_view(), name='menus_by_module'),
    path(r'get_functionality_acces/', FuncionalidadPerfilAcceso.as_view(), name='get_functionality_acces'),
    path(r'verify_token/', VerifyTokhenAuthentication.as_view(), name='verify_token'),

]

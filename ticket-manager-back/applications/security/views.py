import random
import string

from django.contrib.auth import login
from django.db.models import Q
from knox.auth import TokenAuthentication
from knox.crypto import hash_token
from knox.models import AuthToken
from knox.views import LoginView as KnoxLoginView
from knox.views import LogoutView as KnoxLogoutView
from rest_framework import status
from rest_framework.authtoken.serializers import AuthTokenSerializer
from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from applications.security.models import User, Module, Profile, UserProfile, Functionality, ProfileFunctionality, Menu
from applications.security.serializers import ModuleSerializer, MenuSerializer, UserSerializerSelf


class LoginView(KnoxLoginView):
    permission_classes = (AllowAny,)

    def post(self, request, format=None):
        serializer = AuthTokenSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        login(request, user)
        response = super(LoginView, self).post(request, format=None)
        user_data = UserSerializerSelf(user, context={'request': request}).data
        final_response = Response({**response.data, 'user': user_data})
        return final_response


class UserPassword(APIView):
    http_method_names = ['post']

    # authentication_classes = (TokenAuthentication,)
    # permission_classes = [permisions.IsAuthenticated]

    def post(self, request):
        response = Response()
        try:
            user = User.objects.get(username=request.data['username'])
            caracteres = string.ascii_letters + string.digits
            new_password = ''.join(random.choice(caracteres) for _ in range(5))
            user.set_password(new_password)
            user.save()
            # send_mail(
            #     "Restablecimiento de contraseña",
            #     f'Su nueva contrasenia es {new_password} porfavor cambiela',
            #     "mbravo1951@hotmail.com",
            #     [f'{user.email}',],
            # )
            print(f'La nueva contraseña es {new_password}')
            response.data = {'username': request.data['username']}
        except User.DoesNotExist as e:
            response.data = {'username': None}
        finally:
            return response


class ModulesByUser(ListAPIView):
    serializer_class = ModuleSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Module.objects.get_modules_by_user(user=self.request.user).order_by('order')


class MenusByModule(ListAPIView):
    serializer_class = MenuSerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        module = self.request.GET.get('module', None)
        return Menu.objects.get_menus_by_module(module)


class FuncionalidadPerfilAcceso(APIView):
    http_method_names = ['get']
    authentication_classes = (TokenAuthentication,)
    permission_classes = [IsAuthenticated]

    def get(self, request):
        response = Response()
        url = self.request.GET.get('url', None)
        authorization = request.headers.get('Authorization')
        try:
            auth_token = AuthToken.objects.filter(digest=hash_token(authorization.split('Token ')[-1])).first()
            user = auth_token.user
            profiles = Profile.objects.filter(
                id__in=UserProfile.objects.filter(user=user).distinct().values_list('profile', flat=True))
            functionality = Functionality.objects.get(url=url)
            if ProfileFunctionality.objects.filter(Q(functionality=functionality) & Q(profile__in=profiles)).exists():
                response.data = {'access': True}
            else:
                response.data = {'access': False}
        except (User.DoesNotExist, Functionality.DoesNotExist):
            response.data = {'access': False}
        finally:
            return response


class VerifyTokhenAuthentication(APIView):
    http_method_names = ['get']
    authentication_classes = [TokenAuthentication, ]
    permission_classes = [IsAuthenticated, ]

    def get(self, request):
        if self:
            pass
        if request.auth:
            authorization = request.headers.get('Authorization')
            return Response({
                'expiry': request.auth.expiry,
                'token': authorization.split('Token ')[-1],
                'user': UserSerializerSelf(request.auth.user, context={'request': request}).data
            })
        return Response(status=status.HTTP_404_NOT_FOUND)


class LogoutView(KnoxLogoutView):
    authentication_classes = [TokenAuthentication, ]
    permission_classes = [IsAuthenticated, ]

    def post(self, request, *args, **kwargs):
        response = super(LogoutView, self).post(request, *args, **kwargs)
        return response

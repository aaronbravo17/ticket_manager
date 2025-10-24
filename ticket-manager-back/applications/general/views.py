import datetime

from auditlog.context import set_actor
from django.core.mail import send_mail
from knox.auth import TokenAuthentication
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet

from applications.core import enumerators
from applications.general.models import Company, Employee
from applications.general.serializers import CompanySerializer
from applications.security.models import User


class ListViewActCompanies(ModelViewSet):
    queryset = Company.objects.filter(status='ACT').order_by('-created').distinct()
    serializer_class = CompanySerializer
    authentication_classes = (TokenAuthentication,)
    permission_classes = (AllowAny,)

    def list(self, request, *args, **kwargs):
        response = super(ListViewActCompanies, self).list(request, *args, **kwargs)
        return response

    def retrieve(self, request, *args, **kwargs):
        response = super(ListViewActCompanies, self).retrieve(request, *args, **kwargs)
        return response

    def create(self, request, *args, **kwargs):
        response = super(ListViewActCompanies, self).create(request, *args, **kwargs)
        return response

    def update(self, request, *args, **kwargs):
        response = super(ListViewActCompanies, self).update(request, *args, **kwargs)
        return response

    def destroy(self, request, *args, **kwargs):
        response = super(ListViewActCompanies, self).destroy(request, *args, **kwargs)
        return response


class ListViewInaCompanies(ModelViewSet):
    queryset = Company.objects.filter(status='INA').order_by('-created').distinct()
    serializer_class = CompanySerializer


class SendEmployeeMailsView(APIView):
    http_method_names = ['post']

    authentication_classes = [TokenAuthentication, ]
    permission_classes = [IsAuthenticated, ]

    def post(self, request):
        if self:
            pass
        employess = Employee.objects.filter(id__in=request.data)
        for employee in employess:
            send_mail('hola', f'Mail enviado {employee.name} con id {employee.id}', 'aaronbravoepn@gmail.com',
                      ['aaron_mi22@hotmail.com'])
            print(f'mail enviado {employee.name}')
        return Response(status=status.HTTP_204_NO_CONTENT)


class CreateEmployeeView(APIView):
    http_method_names = ['post']

    def post(self, request):
        if self:
            pass
        actor = User.objects.get(pk=3)
        with set_actor(actor):
            name = request.data.get('name')
            for i in range(2000):
                Employee.objects.create(name=f'{i + 1}: {name}', age=i, address=f'address: {i}', salary=i,
                                        department=enumerators.DEPARTMENTS_CHOICES[0][0],
                                        joining_date=datetime.datetime.now())

        return Response({'date': f'{datetime.datetime.now()}, 200 registros creados'}, status=status.HTTP_201_CREATED)

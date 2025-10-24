from knox.auth import TokenAuthentication
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from applications.core.mixins import DeleteMultipleMixin
from applications.core.pagination import CustomNumberPagination
from applications.core.view_sets import FilteredModelViewSet, GenericFilteredViewSet
from applications.general.models import Employee
from applications.general.serializers import EmployeeSerializer


class EmployeeViewSet(viewsets.ModelViewSet, DeleteMultipleMixin):
    queryset = Employee.objects.order_by('-created')
    serializer_class = EmployeeSerializer

    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)

    def list(self, request, *args, **kwargs):
        response = super(EmployeeViewSet, self).list(request, *args, **kwargs)
        return response

    def create(self, request, *args, **kwargs):
        response = super(EmployeeViewSet, self).create(request, *args, **kwargs)
        return response

    def retrieve(self, request, *args, **kwargs):
        response = super(EmployeeViewSet, self).retrieve(request, *args, **kwargs)
        return response

    def update(self, request, *args, **kwargs):
        response = super(EmployeeViewSet, self).update(request, *args, **kwargs)
        return response

    def destroy(self, request, *args, **kwargs):
        response = super(EmployeeViewSet, self).destroy(request, *args, **kwargs)
        return response


class PaginatedEmployeeViewSet(FilteredModelViewSet, DeleteMultipleMixin):
    serializer_class = EmployeeSerializer
    queryset = Employee.objects.filter(
        # # Q(status='ACT') &
        # # Q(joining_date__range=(datetime.datetime.now() - datetime.timedelta(days=30*6), datetime.datetime.now()))
        # Q(joining_date__date__range=(datetime.date(1950,1,1), datetime.date(1980,12,31)))
        # # Q(date_joined__lte=date.today())
    ).order_by('-id')
    http_method_names = ['post', 'put','delete']
    pagination_class = CustomNumberPagination
    pagination_class.page_size = 20

    # authentication_classes = (TokenAuthentication,)
    # permission_classes = (IsAuthenticated,)

    def create(self, request, *args, **kwargs):
        response = super(PaginatedEmployeeViewSet, self).create(request, *args, **kwargs)
        return response

    def destroy(self, request, *args, **kwargs):
        response = super(PaginatedEmployeeViewSet, self).destroy(request, *args, **kwargs)
        return response
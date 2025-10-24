from rest_framework import serializers

from applications.general.models import Company, Employee, ProductCategory


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = [
            'id',
            'status',
            'created',
            'updated',
            'deleted',
            'ruc',
            'email',
            'company_name',
            'address'
        ]


class ProductCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCategory
        fields = '__all__'


class CompanySerializerForSells(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = [
            'company',
            'code',
            'email',
            'server',
        ]


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = [
            'id',
            'status',
            'created',
            'updated',
            'deleted',
            'name',
            'age',
            'address',
            'salary',
            'department',
            'joining_date'
        ]

    # def validate_name(self, name):
    #     if 'aaron' in name:
    #         raise serializers.ValidationError('El nombre no puede ser aaron')
    #     return name
    #
    # def validate(self, attrs):
    #     print(attrs)
    #     name = attrs.get('name')
    #     status = attrs.get('status')
    #     department = attrs.get('department')
    #     if name == 'ismael' and status == 'INA':
    #         raise serializers.ValidationError('Ismael no puede ser inactivo')
    #     return attrs

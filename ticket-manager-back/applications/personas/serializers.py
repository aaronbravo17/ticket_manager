from rest_framework import serializers

from applications.personas.models import Person, Department


class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = [
            'id', 'name',
            'second_name', 'last_name', 'second_last_name', 'address', 'email', 'birth_date', 'state', 'created_date',
            'changed_date',
        ]


class DepartmentSerializer(serializers.ModelSerializer):
    persons_objs = PersonSerializer(source='persons', many=True, read_only=True)
    persons = serializers.PrimaryKeyRelatedField(many=True, queryset=Person.objects.all(), write_only=True)

    class Meta:
        model = Department
        fields = [
            'id', 'name',
                  #####################
                  'persons_objs', 'persons']
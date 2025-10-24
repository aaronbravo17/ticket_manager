from rest_framework import serializers

from applications.security.models import User
from applications.security.serializers import UserSerializer
from applications.tickets.models import Reservation, Destination


class DestinationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Destination
        fields = [
            'id',
            'name',
            'code',
            'created_at',
        ]


class ReservationSerializer(serializers.ModelSerializer):
    user_obj = UserSerializer(source='user', read_only=True)
    destination_obj = DestinationSerializer(source='destination', read_only=True)
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), write_only=True)
    destination = serializers.PrimaryKeyRelatedField(queryset=Destination.objects.all(), write_only=True)

    class Meta:
        model = Reservation
        fields = [
            'id',
            'user',
            'user_obj',
            'destination',
            'destination_obj',
            'travel_date',
            'travel_status',
            'created_at',
            'updated_at'
        ]
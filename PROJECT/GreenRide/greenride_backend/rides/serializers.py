from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'password', 'role')

    def create(self, validated_data):
        role = validated_data.get('role', 'passenger').lower()
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            role=role
        )
        return user

# For Rides and Bookings, we use regular Serializers since they are in MongoDB
class RideSerializer(serializers.Serializer):
    id = serializers.CharField(source='_id', read_only=True)
    source = serializers.CharField()
    destination = serializers.CharField()
    date = serializers.CharField()
    time = serializers.CharField()
    seats = serializers.IntegerField()
    driver = serializers.CharField()

class BookingSerializer(serializers.Serializer):
    id = serializers.CharField(source='_id', read_only=True)
    ride_id = serializers.CharField()
    passenger = serializers.CharField()
    source = serializers.CharField()
    destination = serializers.CharField()
    date = serializers.CharField()
    time = serializers.CharField()
    driver = serializers.CharField()

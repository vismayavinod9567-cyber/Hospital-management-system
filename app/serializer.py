from rest_framework import serializers
from app.models import Appointment
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['username','email','password','id']
        read_only_fields=['id']

    def create(self, validated_data):
         return User.objects.create_user(**validated_data)
        


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Appointment
        fields="__all__"
        read_only_fields=['user','appointment_date','appointment_time']

from django.shortcuts import render
from app.serializer import UserSerializer,AppointmentSerializer
from app.models import Appointment
from rest_framework.generics import CreateAPIView,ListAPIView,UpdateAPIView,RetrieveAPIView,DestroyAPIView
from rest_framework import authentication
from rest_framework import permissions
from rest_framework.response import Response


# Create your views here.

class UserCreateView(CreateAPIView):
    serializer_class=UserSerializer

class AppointmentCreateView(CreateAPIView, ListAPIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = AppointmentSerializer

    class AppointmentCreateView(CreateAPIView, ListAPIView):
     authentication_classes=[authentication.TokenAuthentication]
     permission_classes=[permissions.IsAuthenticated]
     serializer_class=AppointmentSerializer

    def get_queryset(self):
        return self.request.user.user_appointment.all()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    

class AppointmentDetailView(RetrieveAPIView,UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=AppointmentSerializer
    lookup_url_kwarg='id'

    def get_queryset(self):
        return self.request.user.user_appointment.all()

class AppointmentDeleteView(DestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    serializer_class=AppointmentSerializer
    lookup_url_kwarg="id"

    def get_queryset(self):
        return self.request.user.user_appointment.all()

    
from django.shortcuts import render
from rest_framework import viewsets,permissions
from quickstart.serializers import UserSerializer,GroupSerializer
from django.contrib.auth.models import Group,User
# Create your views here.

class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticated]

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
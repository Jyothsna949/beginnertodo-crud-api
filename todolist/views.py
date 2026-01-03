from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from .models import Todolist
from .serializers import TodolistSerializer

class TodoViewSet(viewsets.ModelViewSet):
    queryset = Todolist.objects.all()
    serializer_class = TodolistSerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [TokenAuthentication]

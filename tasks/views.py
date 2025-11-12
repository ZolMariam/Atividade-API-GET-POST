from django.shortcuts import render             #A
from rest_framework.decorators import api_view  #B
from .models import Task                        #C
from .serializers import TaskSerializer         #D
from rest_framework.response import Response    #E
from rest_framework import status               #F

# Create your views here.

@api_view(['GET'])
def listar_tarefas(request):
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def criar_tarefa(request):
    serializer = TaskSerializer(data=request.data)
    
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
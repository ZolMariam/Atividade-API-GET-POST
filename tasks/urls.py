from .views import listar_tarefas, criar_tarefa
from django.urls import path

urlpatterns = [
    path('tasks-list/', listar_tarefas),
    path('task-create/', criar_tarefa),
]
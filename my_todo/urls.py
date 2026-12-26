from django.urls import path
from django.views.generic.base import TemplateView
from . import views
app_name = 'my_todo'
urlpatterns = [
    path('', views.get_todos, name='todos'),
    path('/todos/add', views.add_todo, name='new_todo'),

]
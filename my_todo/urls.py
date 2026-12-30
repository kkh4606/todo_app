from django.urls import path
from django.views.generic.base import TemplateView
from . import views

app_name = 'my_todo'
urlpatterns = [
    path('', views.task_list, name='index'),
    path('toggle/<int:pk>', views.toggle_task, name='toggle_task'),
    path('delete/<int:task_id>', views.delete_task, name='delete_task'),
    path('update/<int:task_id>', views.update_task, name='update_task'),

]

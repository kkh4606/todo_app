from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .models import Todo
from .forms import TodoForm


# Create your views here.


@login_required
def task_list(request):
    tasks = Todo.objects.order_by('-date_created')
    return render(request, 'home.html', {'tasks': tasks})


@login_required
def add_task(request):

    form = TodoForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        new_todo = form.save(commit=False)

        new_todo.owner = request.user

        new_todo.save()

        return redirect('my_todo:index')

    return render(request, 'add_task.html', {'form': form})


def edit_todo(request): ...


def delete_todo(request): ...

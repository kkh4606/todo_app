from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .models import Todo
from .forms import TodoForm


# Create your views here.
@login_required
def task_list(request):
    tasks = Todo.objects.filter(owner=request.user)
    form = TodoForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        new_todo = form.save(commit=False)

        new_todo.owner = request.user

        new_todo.save()

        return redirect('my_todo:index')

    context = {'tasks': tasks, 'form': form}

    return render(request, 'home.html', context)


@login_required
def toggle_task(request, pk):

    task = get_object_or_404(Todo, pk=pk)
    task.completed = not task.completed

    task.save()

    return redirect('my_todo:index')


@login_required
def delete_task(request, task_id):

    task = Todo.objects.get(id=task_id)

    task.delete()

    return redirect('my_todo:index')

@login_required
def update_task(request, task_id):
    task = Todo.objects.get(id=task_id)



    if request.method != 'POST':

        # form with old data
        form = TodoForm(instance=task)

    else:

        form = TodoForm(data=request.POST, instance=task)

        if form.is_valid():

            up_task = form.save(commit=False)

            up_task.owner = request.user

            up_task.save()

            return redirect('my_todo:index')


    context = {'form' : form, 'task' : task}

    return render(request, 'update_task.html', context)





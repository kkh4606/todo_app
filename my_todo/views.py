from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from .models import Todo
from .forms import TodoForm


# Create your views here.

@login_required
def get_todos(request):

    todos = Todo.objects.order_by('date_created')

    return render(request,'home.html', {'todos' : todos})

@login_required
def add_todo(request):

    if request.method != 'POST':
        form = TodoForm()

    else:

        form = TodoForm(data=request.POST)

        if form.is_valid():

            new_todo = form.save(commit=False)
            new_todo.owner = request.user

            new_todo.save()
            return redirect('my_todo:todos')

    context = {"form": form}
    return render(request, 'create_todo.html', context)



def edit_todo(request):
    ...

def delete_todo(request):
    ...



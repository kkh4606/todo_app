from django import forms
from .models import Todo


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['todo']
        labels = {'todo': ''}
        widgets = {
            'todo': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Add new todo'},

            ),

        }

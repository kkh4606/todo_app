from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Todo(models.Model):
    task = models.CharField(max_length=100)
    date_created = models.DateTimeField(auto_now_add=True)
    completed = models.BooleanField(default=False)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)


    class Meta:
        ordering = ['completed', '-date_created']

    def __str__(self):
        return self.task



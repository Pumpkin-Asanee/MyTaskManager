from datetime import date
from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Task(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='tasks'
    )
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    Creation_Date = models.DateField(default=date.today)
    description = models.CharField(max_length=200 , default="")

    def __str__(self):
        return self.title

from django.db import models
from django.contrib import admin

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    roll_number = models.CharField(max_length=10)
    course = models.CharField(max_length=100)

admin.site.register(Student)


from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    hire_date = models.DateField()
    job = models.CharField(max_length=50)
    salary = models.IntegerField()

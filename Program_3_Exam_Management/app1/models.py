from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=50)
    usn = models.CharField(max_length=20)
    subject = models.CharField(max_length=30)
    grade = models.CharField(max_length=2)

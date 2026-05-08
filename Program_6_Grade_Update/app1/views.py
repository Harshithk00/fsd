from django.shortcuts import render
from .models import Student

def form(request):
    if request.method == "POST":
        name = request.POST['name']
        usn = request.POST['usn']
        dept = request.POST['dept']
        grade = request.POST['grade']
        Student.objects.create(name=name, usn=usn, dept=dept, grade=grade)
    return render(request, "form.html")

def update_grade(request):
    data = None
    if request.method == "POST":
        name = request.POST['name']
        new_grade = request.POST['new_grade']
        Student.objects.filter(name=name).update(grade=new_grade)
        data = Student.objects.filter(name=name)
    return render(request, "update.html", {"students": data})

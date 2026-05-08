from django.shortcuts import render
from .models import Student

def form(request):
    if request.method == "POST":
        name = request.POST['name']
        usn = request.POST['usn']
        subject = request.POST['subject']
        grade = request.POST['grade']
        Student.objects.create(name=name, usn=usn, subject=subject, grade=grade)
    return render(request, "form.html")

def grade_o(request):
    data = Student.objects.filter(grade="O")
    return render(request, "display.html", {"students": data})

from django.shortcuts import render
from .models import Student

def form(request):
    if request.method == "POST":
        name = request.POST['name']
        usn = request.POST['usn']
        sem = request.POST['sem']
        fee = request.POST['fee']
        Student.objects.create(name=name, usn=usn, sem=sem, fee_status=fee)
    data = Student.objects.all()
    return render(request, "form.html", {"students": data})

def delete_unpaid(request):
    Student.objects.filter(fee_status="No").delete()
    data = Student.objects.all()
    return render(request, "display.html", {"students": data})

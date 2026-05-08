from django.shortcuts import render
from .models import Student

def form(request):
    if request.method == "POST":
        usn = request.POST['usn']
        name = request.POST['name']
        company = request.POST['company']
        Student.objects.create(usn=usn, name=name, company=company)
    return render(request, "form.html")

def amazon(request):
    data = Student.objects.filter(company="Amazon")
    return render(request, "display.html", {"students": data})

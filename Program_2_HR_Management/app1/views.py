from django.shortcuts import render
from .models import Employee

def form(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        date = request.POST['date']
        job = request.POST['job']
        salary = request.POST['salary']
        Employee.objects.create(name=name, email=email, phone=phone,
                                hire_date=date, job=job, salary=salary)
    return render(request, "form.html")

def high_salary(request):
    data = Employee.objects.filter(salary__gt=50000)
    return render(request, "display.html", {"emps": data})

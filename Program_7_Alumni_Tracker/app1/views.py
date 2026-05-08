from django.shortcuts import render
from .models import Alumni

def form(request):
    if request.method == "POST":
        name = request.POST['name']
        usn = request.POST['usn']
        year = request.POST['year']
        company = request.POST['company']
        Alumni.objects.create(name=name, usn=usn, year=year, company=company)
    return render(request, "form.html")

def search(request):
    data = None
    if request.method == "POST":
        year = request.POST['year']
        data = Alumni.objects.filter(year=year)
    return render(request, "display.html", {"students": data})

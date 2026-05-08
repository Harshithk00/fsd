from django.shortcuts import render
from .models import Faculty

def form(request):
    if request.method == "POST":
        fid = request.POST['fid']
        title = request.POST['title']
        name = request.POST['name']
        branch = request.POST['branch']
        Faculty.objects.create(fid=fid, title=title, name=name, branch=branch)
    return render(request, "form.html")

def result(request):
    data = Faculty.objects.filter(branch="CSE", title="Professor")
    return render(request, "display.html", {"fac": data})

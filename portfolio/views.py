from django.shortcuts import render
from .models import Introduction, Qualification, Project


# Create your views here.
def home(request):
    introduction = Introduction.objects.first()
    return render(request, 'home.html', {'introduction': introduction})


def projects(request):
    
    projects = Project.objects.all()
    return render(request, 'projects.html', {'projects': projects})


def qualifications(request):
    qualifications = Qualification.objects.all()
    return render(request, 'qualifications.html', {'qualifications': qualifications})

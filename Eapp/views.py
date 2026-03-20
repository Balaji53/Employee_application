
from django.http import HttpResponse
from django.shortcuts import render

from empl.models import Employee



def home(request):
    employe = Employee.objects.all()
    
    context = {
        'employe': employe
    }
    return render(request,'home.html', context)
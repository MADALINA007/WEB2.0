from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor

# Create your views here.

def home(request):
    return HttpResponse('<h1>Welcome to the home page!</h1>')

def doctor_list(request):
    doctorList = Doctor.objects.all()
    return render (request, 'account/doctor_list.html', {'doctors': doctorList})
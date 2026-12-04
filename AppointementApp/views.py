
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
urlpatterns = [
    path('appointments/', appointment_views.appointment_list, name='appointment_list'),
    path('doctors/', account_views.doctor_list, name='doctor_list'),
]
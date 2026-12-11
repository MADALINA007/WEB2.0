
from pathlib import __all__
from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .models import Appointment
from AccountApp import views as account_views
from .forms import rdvFormModel

# Create your views here.
urlpatterns = [
    path('appointments/', appointment_views.appointment_list, name='appointment_list'),
    path('doctors/', account_views.doctor_list, name='doctor_list'),
]

def listRdvs(request):
    rdvList= Appointment.objects.all().order_by('-appointment_date')
    context={
        'rdvs': rdvList,
        'titre': "liste des rendez-vous"
    }
    return render(request, 'rdvs/rdv_list.html', context)

class rdvListView(ListView):
    model = Appointment
    template_name = 'rdvs/rdv_list.html'
    context_object_name = 'rdvs'
    def get_queryset(self):
        return Appointment.objects.all().exclude(status='cancelled'),

class addRdv(CreateView):
    model = Appointment
    form_class = rdvFormModel
    template_name = 'rdvs/rdv_form.html'
    #fields = ['reason', 'status', 'appointment_date', 'duration_mintues', 'patient', 'doctor']
    #fields =[__all__]
    success_url = reverse_lazy('listRDV')
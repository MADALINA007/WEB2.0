from django import forms
from .models import Appointment

class rdvFormModel(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['reason', 'appointment_date', 'patient', 'doctor']
        widgets = {
            'appointment_date': forms.DateInput(attrs={'type':'date'}),
            'reason': forms.Textarea(attrs={'rows': 3, 'cols': 40}),
            'patient': forms.Select(attrs={'class': 'form-control'}),
            'doctor': forms.Select(attrs={'class': 'form-control'}),
        }
        
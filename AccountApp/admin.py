from django.contrib import admin
from AccountApp.models import Doctor, Patient, Speciality,User
from AppointementApp.models import Appointment
 
class appointmentDoctor(admin.StackedInline):
    model = Appointment
    extra = 1

class doctorAdmin(admin.ModelAdmin):
    inlines = [appointmentDoctor]

admin.site.register(Doctor,doctorAdmin)
admin.site.register(Patient)
admin.site.register(User)
admin.site.register(Speciality)

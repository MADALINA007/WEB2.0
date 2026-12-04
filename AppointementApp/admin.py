from django.contrib import admin
from AppointementApp.models import Appointment

# Register your models here.
@admin.action(description='confirm selected appointments')
def confirm_appointments(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')

@admin.action(description='cancel selected appointments')
def cancel_appointments(modeladmin, request, queryset):
    queryset.update(status='CANCELLED')

@admin.register(Appointment)
class appointmentAdminPersonaliser(admin.ModelAdmin):
    list_display = ('reason','status','appointment_date','patient','doctor')
    list_filter = ('reason','status')
    search_fields = ('reason','status')
    ordering = ('appointment_date',)
    list_per_page = 2
    list_editable = ('status','appointment_date')
    readonly_fields = ('status','reason')
    fieldsets = (
        ('docteur/patient',{'fields':('doctor','patient')}),
        ('rdv infos',{'fields':('reason','status')}),
        ('rdv date',{'fields':('appointment_date','duration_mintues')}),
    )
    actions = [confirm_appointments, cancel_appointments]
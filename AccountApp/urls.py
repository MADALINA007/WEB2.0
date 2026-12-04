from django.urls import path
from .views import doctor_list, home
urlpatterns = [
    path('home/', home, name='AccountApp_home'),
    path('doctors/', doctor_list, name='AccountApp_doctor_list')
]
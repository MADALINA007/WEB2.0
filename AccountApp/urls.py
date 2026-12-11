from django.urls import path
from . import views 
from AccountApp import views
urlpatterns = [
    path('home/', views.home, name='AccountApp_home'),
    path('doctors/', views.doctor_list, name='AccountApp_doctor_list'),
    path('doctorsLV/', views.doctorListView.as_view(), name='doctorsLV'),
    path('doctors/<int:doctor_id>/', views.doctorDetail.as_view(), name='doctorDetail'),
    path('doctors/<int:pk>/', views.doctorDetailView.as_view(), name='doctor_detail')
]
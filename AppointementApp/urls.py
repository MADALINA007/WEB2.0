from django.urls import path
from . import views 


urlpatterns = [
    path('',views.listRdvs,name='listRDV'),
    path('add/',views.addRdv.as_view(),name='addRDV'),
]


from django.urls import path 
from .import views 


urlpatterns = [
    path("cars/",  views.car_list_create,  name='car_list'),
]


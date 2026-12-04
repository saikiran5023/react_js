from django.contrib import admin
from django.urls import path, include
from .import views

urlpatterns = [
    path('', views.home),
    path('about', views.about),
    path('register', views.registration),
    path('customer_data', views.customer_data),
    path('delete_customer', views.delete_customer)

]
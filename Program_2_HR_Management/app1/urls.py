from django.urls import path
from . import views

urlpatterns = [
    path('', views.form),
    path('high/', views.high_salary),
]

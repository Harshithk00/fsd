from django.urls import path
from . import views

urlpatterns = [
    path('', views.form),
    path('grade/', views.grade_o),
]

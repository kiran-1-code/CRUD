
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/', views.view_students, name='view_students'),
]

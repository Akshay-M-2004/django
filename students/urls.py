from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list),                 # /api/students/
    path('adults/', views.adult_students),        # /api/students/adults/
]

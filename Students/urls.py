from django.contrib import admin
from django.urls import path,include
from .views import *

urlpatterns = [
    path('students/',StudentList.as_view()),
    path('students/add',StudentAdd.as_view()),
    path('students/edit/<int:sp>/',StudentEdit.as_view()),
    path('students/delete/<int:sp>/',StudentDelete.as_view()),
]
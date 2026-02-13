from django.urls import path
from .views import StudentList, test_api, student_list
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('students/', StudentList.as_view(), name='student-list'),
    path('student-list/', student_list, name='student_list'),
    
    path('testapi/', views.test_api, name='test_api'),
    path('studentform/', views.student_form, name='student_form'),
    
]
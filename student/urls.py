from django.urls import path
from . import views

urlpatterns = [
     path('', views.home , name='home'),
     path('add_student/', views.add_student, name='add_student'),
     path('all_student/', views.all_student, name='all_student'),
     path('delete_student/<int:student_id>/', views.delete_student, name='delete_student'),
     path('edit_student/<int:student_id>/', views.edit_student, name='edit_student'),
     path('view_student/<int:student_id>/', views.view_student, name='view_student'),
]
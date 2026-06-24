from django.contrib import admin
from .models import Student
# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
     list_display = ('id','name','profile_picture','email', 'age','gender','department','phone_number','session')
     search_fields = ('name', 'email')
     list_filter = ('enrollment_date', 'department')

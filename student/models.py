from django.db import models

# Create your models here.
class Student(models.Model):
     id = models.AutoField(primary_key=True)
     name = models.CharField(max_length=100)
     profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)
     email = models.EmailField(unique=True)
     age = models.IntegerField()
     enrollment_date = models.DateField(auto_now_add=True)
     address = models.TextField(blank=True, null=True)
     phone_number = models.CharField(max_length=15, blank=True, null=True)
     gender = models.CharField(max_length=10, blank=True, null=True)
     department = models.CharField(max_length=50, blank=True, null=True)
     session = models.CharField(max_length=20, blank=True, null=True)

     def __str__(self):
          return self.name

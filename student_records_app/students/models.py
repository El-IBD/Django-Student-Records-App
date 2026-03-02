from django.db import models

# Create your models here.
from django.db import models

class Member(models.Model):
  firstname = models.CharField(max_length=30)
  lastname = models.CharField(max_length=30)

class StudentInformation(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    faculty = models.CharField(max_length=30)
    department = models.CharField(max_length=30)
    matric_number = models.CharField(max_length=9)
    email = models.EmailField(unique=True)
    age = models.IntegerField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


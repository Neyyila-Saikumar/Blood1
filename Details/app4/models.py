from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=7)                        
    age = models.IntegerField()
    phno = models.IntegerField(primary_key=True)

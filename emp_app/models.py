from django.db import models

# Create your models here.

class student(models.Model):
    name= models.CharField(max_length=100)
    id= models.IntegerField(primary_key=True)
    email= models.EmailField(max_length=100)


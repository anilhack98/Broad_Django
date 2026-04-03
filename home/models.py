from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=20)
    address=models.CharField(max_length=20,null=True,blank=True)
    label=models.CharField(max_length=10,null=True,blank=True)

    def __str__(self):
        return f'{self.name}'
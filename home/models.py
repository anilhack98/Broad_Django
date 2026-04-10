from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=20)
    address=models.CharField(max_length=20,null=True,blank=True)
    label=models.CharField(max_length=10,null=True,blank=True)

    def __str__(self):
        return f'{self.name}'

class Grade(models.Model):
    name=models.CharField(max_length=10,verbose_name="Name of Grade")
    no_of_student=models.IntegerField(default=0,help_text="No of student in grade")
    is_active=models.BooleanField(default=False)
    percentage=models.FloatField()
    desc=models.TextField()
    desc=models.TextField()
    value=models.DecimalField(max_digits=10,decimal_places=2,default="1.1")

    class Meta:
        db_table="grade"
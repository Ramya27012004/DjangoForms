from django.db import models

# Create your models here.
class Student(models.Model):
    stname=models.CharField()
    stage=models.IntegerField()
    gender=models.CharField()
    cource=models.CharField()
    password=models.CharField()
    address=models.CharField()
    def __str__(self):
        return self.stname



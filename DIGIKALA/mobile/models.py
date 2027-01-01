from django.db import models

# Create your models here.

class Mobile(models.Model):
    brand = models.CharField(max_length=20)
    price = models.IntegerField()
    gen = models.CharField(max_length=20)
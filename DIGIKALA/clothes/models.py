from django.db import models

# Create your models here.

class Clothes(models.Model):
    size = models.CharField(max_length=20)
    gender = models.CharField(max_length=20)
    price = models.IntegerField()
from django.db import models

class Prod(models.Model):
    name=models.CharField(max_length=20)
    sizes=models.CharField(max_length=20)
    price=models.FloatField(null=True,blank=True)

# Create your models here.

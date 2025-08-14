from django.db import models

# Create your models here.
class urlModel(models.Model):
    long_url=models.CharField(max_length=100)
    shrt_url=models.CharField(max_length=100,unique=True)
    
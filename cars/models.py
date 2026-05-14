from django.db import models


class Car(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    is_premium = models.BooleanField(default=False)
    is_vip = models.BooleanField(default=False)
    price = models.PositiveIntegerField(default=0)
    manufacture_year = models.PositiveIntegerField()

    def __str__(self):
        return self.brand 
    

    
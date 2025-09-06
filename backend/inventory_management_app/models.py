from django.db import models
from . import constants

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100, null=False)
    price = models.FloatField(null=False)
    quantity = models.IntegerField(null=False)
    category = models.CharField(max_length=50, null=False, choices=constants.PRODUCT_TYPES, default='---SELECT---')
    purchase_date = models.DateField(auto_now_add=True, null=False)
    expiry_date = models.DateField(null=False)
    mode_of_payment = models.CharField(max_length=20, choices=constants.MODES_OF_PAYMENT, default='---SELECT---')
    description = models.CharField(max_length=500, blank=True, default='')
    notes = models.CharField(max_length=500, blank=True, default='')
    is_expensive = models.BooleanField(default=False)

    def __str__(self):
        return self.name

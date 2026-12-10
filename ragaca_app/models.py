from django.db import models

class CustomManager(models.Manager):
    def expensive_items(self):
        return self.filter(price__gt=100)

    def cheap_items(self):
        return self.filter(price__lt=10)

class Item(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    item_objects = CustomManager()

    def __str__(self):
        return self.title

# Create your models here.


from django.db import models


class Customer(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=255, unique=True)
    city = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        db_table = 'customers'

    def __str__(self):
        return self.name
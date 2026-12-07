# Auxiliary model: geographic reference data, not required for core replacement.
from django.db import models


class NaturalearthCountries(models.Model):
    id = models.AutoField(primary_key=True)
    admin = models.CharField(max_length=50)
    admin_a3 = models.CharField(max_length=3)
    type = models.CharField(max_length=50)
    coordinates = models.TextField()

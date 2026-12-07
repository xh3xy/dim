# Auxiliary model: geographic reference data, not required for core replacement.
from django.db import models


class GeodataPlaces(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=200)
    longitude = models.FloatField()
    latitude = models.FloatField()
    country_code = models.CharField(max_length=2)
    admin1_code = models.CharField(max_length=20, blank=True, null=True)
    admin2_code = models.CharField(max_length=80, blank=True, null=True)
    modification_date = models.DateField()
    admin1_name = models.CharField(blank=True, null=True)
    admin2_name = models.CharField(blank=True, null=True)
    alternate_names = models.CharField(blank=True, null=True)

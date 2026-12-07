# Auxiliary model: geographic reference data, not required for core replacement.
from dim.config import config
from django.db import models


class GeodataPlaces(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=200)
    longitude = models.FloatField()
    latitude = models.FloatField()
    country_code = models.CharField(db_column='countryCode', max_length=2)
    admin1_code = models.CharField(db_column='admin1Code', max_length=20, blank=True, null=True)
    admin2_code = models.CharField(db_column='admin2Code', max_length=80, blank=True, null=True)
    modification_date = models.DateField(db_column='modificationDate')
    admin1_name = models.CharField(db_column='admin1Name', blank=True, null=True)
    admin2_name = models.CharField(db_column='admin2Name', blank=True, null=True)
    alternate_names = models.CharField(db_column='alternateNames', blank=True, null=True)

    class Meta:
        managed = config.db_managed
        db_table = 'geodata_places'
# Auxiliary model: stores migration implementation overrides.
from django.db import models


class MigrationOverrides(models.Model):
    name = models.CharField(primary_key=True)
    value = models.JSONField()

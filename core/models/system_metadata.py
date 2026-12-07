
from django.db import models


class SystemMetadata(models.Model):
    key = models.CharField(primary_key=True)
    value = models.JSONField()

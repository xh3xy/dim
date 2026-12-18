# from core.dtos.json_schema import JsonSchemaDto
from django.contrib.postgres.fields import ArrayField
from django.db import models

from src.core.enums import WorkflowType
from src.core.models.mixins import UuidPrimaryMixin
from src.core.models.plugin import Plugin


class PluginMethod(UuidPrimaryMixin):
    # id - Inherited
    plugin = models.ForeignKey(
        Plugin,
        models.CASCADE,
    )
    name = models.CharField()
    title = models.CharField()
    description = models.CharField()
    types = ArrayField(models.CharField(max_length=None, choices=WorkflowType.choices))
    host_functions = models.BooleanField(default=False)
    allowed_hosts = ArrayField(models.CharField(max_length=None), default=list)
    # schema = SchemaField(schema=JsonSchemaDto, null=True)
    ui_hints = ArrayField(models.CharField(max_length=None), default=list)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["plugin", "name"],
                name="plugin_method_pluginId_name_uq",
            ),
        ]

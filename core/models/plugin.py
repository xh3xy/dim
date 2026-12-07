from core.dtos.plugin import PluginTemplate
from core.models.mixins import CreatedAtMixin
from core.models.mixins import UpdatedAtMixin
from core.models.mixins import UuidPrimaryMixin
from dim.config import config
from django.db import models
from django_pydantic_field import SchemaField

class Plugin(UuidPrimaryMixin, CreatedAtMixin, UpdatedAtMixin):
    # id - Inherited
    enabled = models.BooleanField(default=True)
    name = models.CharField()
    version = models.CharField()
    title = models.CharField()
    description = models.CharField()
    author = models.CharField()
    wasm_bytes = models.BinaryField(db_column='wasmBytes')
    # created_at - Inherited
    # updated_at - Inherited
    templates = SchemaField(schema=list[PluginTemplate], default=list)
    sha256_hash = models.BinaryField(db_column='sha256hash')

    class Meta:
        managed = config.db_managed
        db_table = 'plugin'
        constraints = [
            models.UniqueConstraint(
                fields=['name'],
                name='plugin_name_uq',
            ),
            models.UniqueConstraint(
                fields=['name', 'version'],
                name='plugin_name_version_uq',
            ),
        ]

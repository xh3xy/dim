# Auxiliary model: closure-table maintenance data.
from core.models.tag import Tag
from dim.config import config
from django.db import models

class TagClosure(models.Model):
    pk = models.CompositePrimaryKey('id_ancestor_id', 'id_descendant_id')
    id_ancestor = models.ForeignKey(
        Tag,
        models.DO_NOTHING,
        db_column='id_ancestor',
        related_name='tag_closure_ancestors',
    )
    id_descendant = models.ForeignKey(
        Tag,
        models.DO_NOTHING,
        db_column='id_descendant',
        related_name='tag_closure_descendants',
    )

    class Meta:
        managed = config.db_managed
        db_table = 'tag_closure'


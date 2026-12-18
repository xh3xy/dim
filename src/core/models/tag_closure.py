# Auxiliary model: closure-table maintenance data.
from django.db import models

from src.core.models.tag import Tag


class TagClosure(models.Model):
    pk = models.CompositePrimaryKey("id_ancestor_id", "id_descendant_id")
    id_ancestor = models.ForeignKey(
        Tag,
        models.DO_NOTHING,
        related_name="tag_closure_ancestors",
    )
    id_descendant = models.ForeignKey(
        Tag,
        models.DO_NOTHING,
        related_name="tag_closure_descendants",
    )

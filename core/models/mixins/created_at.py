from django.db import models


class CreatedAtMixin(models.Model):
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_column='createdAt',
    )

    class Meta:
        abstract = True

from django.db import models
import uuid


class UpdateIdMixin(models.Model):
    update_id = models.UUIDField(
        default=uuid.uuid7,
        db_column='updateId',
    )

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.update_id = uuid.uuid7()

        update_fields = kwargs.get('update_fields')
        if update_fields is not None:
            kwargs['update_fields'] = {*update_fields, 'update_id'}

        super().save(*args, **kwargs)

from django.db import models


class UpdatedAtMixin(models.Model):
    updated_at = models.DateTimeField(
        auto_now=True,
        db_column='updatedAt',
    )

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        update_fields = kwargs.get("update_fields")
        if update_fields:
            kwargs["update_fields"] = {*update_fields, "updated_at"}

        super().save(*args, **kwargs)

from core.models import SystemMetadata
from core.enums import SystemMetadataKey
from core.types.system_metadata import SYSTEM_METADATA_MODELS


def get(key: SystemMetadataKey):
    row = SystemMetadata.objects.filter(key=key).first()
    if row is None:
        return None
    return SYSTEM_METADATA_MODELS[key].model_validate(row.value)

from datetime import datetime

from ninja import Schema

from src.core.enums import SystemMetadataKey


class AdminOnboarding(Schema):
    is_onboarded: bool


class FacialRecognitionState(Schema):
    last_run: str | None = None


class SMLicense(Schema):
    license_key: str
    activation_key: str
    activated_at: datetime


SYSTEM_METADATA_MODELS: dict[SystemMetadataKey, type[Schema]] = {
    SystemMetadataKey.LICENSE: SMLicense,
}

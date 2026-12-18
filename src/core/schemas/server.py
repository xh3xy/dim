from src.core.types.dim_response_schema import DimResponseSchema


class ServerAboutResponseSchema(DimResponseSchema):
    version: str
    version_url: str
    repository: str | None = None
    repository_url: str | None = None
    source_ref: str | None = None
    source_commit: str | None = None
    source_url: str | None = None
    build: str | None = None
    build_url: str | None = None
    build_image: str | None = None
    build_image_url: str | None = None
    nodejs: str | None = None
    ffmpeg: str | None = None
    imagemagick: str | None = None
    libvips: str | None = None
    exiftool: str | None = None
    licensed: bool
    third_party_source_url: str | None = None
    third_party_bug_feature_url: str | None = None
    third_party_documentation_url: str | None = None
    third_party_support_url: str | None = None


class ServerApkLinksSchema(DimResponseSchema):
    arm64v8a: str
    armeabiv7a: str
    universal: str
    x86_64: str


class ServerPingResponseSchema(DimResponseSchema):
    res: str

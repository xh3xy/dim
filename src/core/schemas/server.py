from semver import Version

from core.enums import ServerFeatureLevel
from core.types.dim_response_schema import DimResponseSchema


class ServerMediaTypesResponse(DimResponseSchema):
    video: list[str]
    image: list[str]
    sidecar: list[str]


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


class ServerVersionResponseSchema(DimResponseSchema):
    major: int  # TODO: Force >0
    minor: int  # TODO: Force >0
    patch: int  # TODO: Force >0
    prerelease: int | None = None  # TODO: Force >0
    feature_level: int  # TODO: Force >0

    @classmethod
    def from_semver(cls, version: Version) -> ServerVersionResponseSchema:
        prerelease = None
        if version.prerelease is not None:
            pr_version = version.prerelease.split(".")[-1]
            if pr_version.isdigit():
                prerelease = int(pr_version)

        return cls(
            major=version.major,
            minor=version.minor,
            patch=version.patch,
            prerelease=prerelease,
            feature_level=max(ServerFeatureLevel),
        )


class ServerApkLinksSchema(DimResponseSchema):
    arm64v8a: str
    armeabiv7a: str
    universal: str
    x86_64: str


class ServerPingResponseSchema(DimResponseSchema):
    res: str


class WellKnownImmichApiPath(DimResponseSchema):
    endpoint: str


class WellKnownImmichResponse(DimResponseSchema):
    api: WellKnownImmichApiPath

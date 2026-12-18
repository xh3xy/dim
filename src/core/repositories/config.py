from src.core.schemas.env import BuildMetadataSchema, EnvData
from src.dim.config import config


def get_env() -> EnvData:
    return EnvData(
        port=config.port,
        build_metadata=BuildMetadataSchema(
            build=config.build,
            build_url=config.build_url,
            build_image=config.build_image,
            build_image_url=config.build_image_url,
            repository=config.repository,
            repository_url=config.repository_url,
            source_ref=config.source_ref,
            source_commit=config.source_commit,
            source_url=config.source_url,
            third_party_source_url=config.third_party_source_url,
            third_party_bug_feature_url=config.third_party_bug_feature_url,
            third_party_documentation_url=config.third_party_documentation_url,
            third_party_support_url=config.third_party_support_url,
        ),
    )

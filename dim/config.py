from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
import secrets


class Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="DIM_",
        env_file=".env",
        extra="ignore",
    )

    api_metrics_port: int | None = None
    build_data: str | None = None
    build: str | None = None
    build_url: str | None = None
    build_image: str | None = None
    build_image_url: str | None = None
    config_file: str | None = None
    helmet_file: str | None = None
    #TODO: immich_env: 
    host: str | None = None
    
    ignore_mount_check_errors: bool | None = None
    #TODO: log_level: LogLevelSchema.optional(),
    #TODO: LOG_FORMAT: LogFormatSchema.optional(),
    #TODO: MEDIA_LOCATION: absolutePath,
    microservices_metrics_port: int | None = None
    allow_external_plugins: bool | None = None
    #TODO: PLUGINS_INSTALL_FOLDER: absolutePath,
    port: int = 2283
    repository: str | None = None
    repository_url: str | None = None
    source_ref: str | None = None
    source_commit: str | None = None
    source_url: str | None = None
    telemetry_include: str | None = None
    telemetry_exclude: str | None = None
    third_party_source_url: str | None = None
    third_party_bug_feature_url: str | None = None
    third_party_documentation_url: str | None = None
    third_party_support_url: str | None = None
    allow_setup: bool = True
    #TODO: TRUSTED_PROXIES: trustedProxiesSchema,
    workers_include: str | None = None
    workers_exclude: str | None = None
    db_database_name: str | None = None
    db_hostname: str
    db_password: SecretStr
    db_port: str = "5432"
    db_skip_migrations: bool | None = None
    #TODO: db_ssl_mode
    db_url: str | None = None
    db_username: str
    #TODO: db_vector_extension
    no_color: str | None = None
    redis_hostname: str | None = None
    redis_port: int | None = None
    redis_dbindex: int | None = None
    redis_username: str | None = None
    redis_password: str | None = None
    redis_socket: str | None = None
    redis_url: str | None = None
    
    debug: bool = False
    secret_key: SecretStr = Field(
        default_factory=lambda: SecretStr(secrets.token_urlsafe(64))
    )
    allowed_hosts: list[str] = ["localhost"]

    @model_validator(mode="after")
    def _secret_key_required_in_prod(self):
        if not self.debug and "secret_key" not in self.model_fields_set:
            raise ValueError(
                "DIM_SECRET_KEY variable is mandatory when debug is set to false"
            )
        return self


config = Config()  # pyright: ignore[reportCallIssue]

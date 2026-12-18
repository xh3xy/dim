from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
import secrets


class Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="DIM_",
        env_file=".env",
        extra="ignore",
    )

    allow_setup: bool = True
    debug: bool = False
    db_name: str
    db_user: str
    db_password: SecretStr
    db_host: str
    db_port: str = "5432"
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

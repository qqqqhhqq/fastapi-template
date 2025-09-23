from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, PydanticBaseSettingsSource, YamlConfigSettingsSource, SettingsConfigDict


class DatabaseSettings(BaseModel):
    """数据库配置"""
    type: str = Field(description="数据库类型")
    host: str = Field(description="数据库地址")
    port: int = Field(description="数据库端口")
    username: str = Field(description="数据库用户名")
    password: str = Field(description="数据库密码")
    db: str = Field(description="数据库名称")


class RedisSettings(BaseModel):
    """Redis配置"""
    host: str = Field(description="Redis地址")
    port: int = Field(description="Redis端口")
    password: str = Field(description="Redis密码")
    db: int = Field(description="Redis数据库")


class AppConfig(BaseModel):
    """应用配置"""
    name: str = Field(description="应用名称")
    version: str = Field(description="应用版本")


class AppSettings(BaseSettings):

    app: AppConfig = Field(description="应用配置")
    database: DatabaseSettings = Field(description="数据库配置")
    redis: RedisSettings = Field(description="Redis配置")

    model_config = SettingsConfigDict(
        yaml_file="../../config/config.yaml",
        yaml_file_encoding="utf-8",
    )

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        return (
            init_settings,
            env_settings,
            YamlConfigSettingsSource(settings_cls),
            file_secret_settings,
        )

    @classmethod
    def from_yaml_file(cls, yaml_file: str, **overrides):
        """从指定 yaml 文件加载配置，并可传入初始化覆盖参数"""
        model_config = SettingsConfigDict(
            yaml_file=yaml_file,
            yaml_file_encoding="utf-8",
        )
        return cls(_settings_config=model_config, **overrides)




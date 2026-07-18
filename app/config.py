from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "PDF Job Service"
    app_version: str = "1.0.0"

    debug: bool

    host: str
    port: int

    rabbitmq_host: str 
    rabbitmq_port: int 
    rabbitmq_user: str 
    rabbitmq_password: str 
    rabbitmq_queue: str 

    redis_host: str
    redis_port: int

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
    )


settings = Settings()
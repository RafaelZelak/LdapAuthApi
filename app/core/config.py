from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    LDAP_HOST: str
    LDAP_PORT: int = 389
    LDAP_DOMAIN: str

    class Config:
        env_file = ".env"

settings = Settings()

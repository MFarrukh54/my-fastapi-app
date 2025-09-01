from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DB_URL: str
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    DEBUG: bool = False   # 👈 added this

    class Config:
        env_file = ".env"
        extra = "allow"  # 👈 makes it flexible if more vars exist

settings = Settings()

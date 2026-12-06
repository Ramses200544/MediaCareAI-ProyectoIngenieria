from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str

    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    TOKEN_HOURS: int = 8

    OPENAI_API_KEY: str
    
    model_config = SettingsConfigDict(env_file=".env", env_file_coding="utf-8")

settings = Settings()


    




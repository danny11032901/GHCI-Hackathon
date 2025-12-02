from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    ENVIRONMENT: str = "development"

    # Backend host/port
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000

    # Twilio
    TWILIO_ACCOUNT_SID: str
    TWILIO_AUTH_TOKEN: str
    TWILIO_PHONE_NUMBER: str

    # NLP / Knowledge Base
    EMBEDDING_MODEL_NAME: str
    KB_PATH: str
    EMBEDDINGS_PATH: str

    # TTS / STT
    TTS_MODEL: str
    STT_MODEL: str

    # Admin frontend
    ADMIN_FRONTEND_URL: str = "http://localhost:3000"

    # General
    SECRET_KEY: str = "changeme"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()

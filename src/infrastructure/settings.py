from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

load_dotenv()

class Base(BaseSettings):...

class Settings(Base):
    database_url: str = os.getenv('DATABASE_URL')
    database_echo: bool = os.getenv('DATABASE_ECHO')
    jwt_algorithm: str = 'HS256'
    secret_key: str = os.getenv('JWT_SECRET_KEY')

settings = Settings()
# Configuration file for database connection
# This file contains the settings for connecting to our SQLite database

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Database URL - we're using SQLite which is a simple file-based database
    # The database file will be created in the DataBase folder
    DATABASE_URL: str = "sqlite:///D:/AI Lab/Vehicle/DataBase/vehicle_service.db"
    
    class Config:
        # This allows us to use a .env file if we want to change settings later
        env_file = ".env"

# Create a settings object that we can import in other files
settings = Settings()

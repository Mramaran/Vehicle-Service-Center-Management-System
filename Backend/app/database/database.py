# Database connection setup
# This file sets up the connection to our SQLite database

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from app.configuration.config import settings

# Create the database engine - this is what connects to our database
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False}  # Needed for SQLite
)

# SessionLocal is a class that we'll use to create database sessions
# A session is like a workspace where we can add, update, or delete data
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is the parent class for all our database models
Base = declarative_base()

# Function to get a database session
# We use this in our API endpoints to interact with the database
def get_db():
    db = SessionLocal()
    try:
        yield db  # Give the database session to whoever needs it
    finally:
        db.close()  # Always close the connection when done

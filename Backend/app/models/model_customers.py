# Customer Model - represents the customers table in database
# This defines what columns our customer table will have

from sqlalchemy import Column, Integer, String, TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database.database import Base

class Customer(Base):
    # Table name in the database
    __tablename__ = "customers"
    
    # Columns in the customers table
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)  # Customer name is required
    email = Column(String, unique=True, nullable=False)  # Email must be unique
    phone = Column(String, nullable=False)
    address = Column(String, nullable=True)  # Address is optional
    created_at = Column(TIMESTAMP, server_default=func.now())
    
    # Relationship: One customer can have many vehicles
    vehicles = relationship("Vehicle", back_populates="customer", cascade="all, delete-orphan")

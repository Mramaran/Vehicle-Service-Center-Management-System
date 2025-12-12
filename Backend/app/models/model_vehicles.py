# Vehicle Model - represents the vehicles table in database
# This defines what columns our vehicle table will have

from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base

class Vehicle(Base):
    # Table name in the database
    __tablename__ = "vehicles"
    
    # Columns in the vehicles table
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    customer_id = Column(Integer, ForeignKey("customers.id", ondelete="CASCADE"), nullable=False)
    make = Column(String, nullable=False)  # e.g., Toyota, Honda
    model = Column(String, nullable=False)  # e.g., Camry, Civic
    year = Column(Integer, nullable=False)
    license_plate = Column(String, unique=True, nullable=False)
    mileage = Column(Integer, nullable=True)
    last_service_date = Column(Date, nullable=True)
    
    # Relationships
    customer = relationship("Customer", back_populates="vehicles")
    service_bookings = relationship("ServiceBooking", back_populates="vehicle", cascade="all, delete-orphan")

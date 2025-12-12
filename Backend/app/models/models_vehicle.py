from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.database.database import Base

class Vehicle(Base):
    __tablename__ = "vehicles"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    make = Column(String(50), nullable=False)
    model = Column(String(50), nullable=False)
    year = Column(Integer, nullable=False)
    license_plate = Column(String(20), unique=True, nullable=False, index=True)
    mileage = Column(Integer, nullable=True)
    last_service_date = Column(Date, nullable=True)
    
    # Relationships
    customer = relationship("Customer", back_populates="vehicles")
    service_bookings = relationship("ServiceBooking", back_populates="vehicle", cascade="all, delete")

from sqlalchemy import Column, Integer, String, Date, Numeric, Text, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
import enum

from app.database.database import Base

# Enum for service types
class ServiceType(str, enum.Enum):
    ROUTINE = "Routine"
    REPAIR = "Repair"
    ACCIDENT = "Accident"
    CUSTOM = "Custom"

# Enum for booking status
class BookingStatus(str, enum.Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"
    CANCELLED = "Cancelled"

class ServiceBooking(Base):
    __tablename__ = "service_bookings"

    id = Column(Integer, primary_key=True, index=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id"), nullable=False)
    service_type = Column(SQLEnum(ServiceType), nullable=False)
    booking_date = Column(Date, nullable=False)
    scheduled_date = Column(Date, nullable=False)
    status = Column(SQLEnum(BookingStatus), default=BookingStatus.PENDING, nullable=False)
    estimated_cost = Column(Numeric(10, 2), nullable=True)
    actual_cost = Column(Numeric(10, 2), nullable=True)
    mechanic_notes = Column(Text, nullable=True)
    customer_notes = Column(Text, nullable=True)
    
    # Relationship
    vehicle = relationship("Vehicle", back_populates="service_bookings")

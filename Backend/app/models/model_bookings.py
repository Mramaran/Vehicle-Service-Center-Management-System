# ServiceBooking Model - represents the service_bookings table in database
# This defines what columns our service booking table will have

from sqlalchemy import Column, Integer, String, Date, DECIMAL, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship
from app.database.database import Base

class ServiceBooking(Base):
    # Table name in the database
    __tablename__ = "service_bookings"
    
    # Columns in the service_bookings table
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    vehicle_id = Column(Integer, ForeignKey("vehicles.id", ondelete="CASCADE"), nullable=False)
    service_type = Column(String, nullable=False)  # Routine, Repair, Accident, Custom
    booking_date = Column(Date, nullable=False)
    scheduled_date = Column(Date, nullable=False)
    status = Column(String, default="Pending")  # Pending, In Progress, Completed, Cancelled
    estimated_cost = Column(DECIMAL(10, 2), nullable=True)
    actual_cost = Column(DECIMAL(10, 2), nullable=True)
    mechanic_notes = Column(String, nullable=True)
    customer_notes = Column(String, nullable=True)
    
    # Add constraints for service_type and status
    __table_args__ = (
        CheckConstraint(
            "service_type IN ('Routine', 'Repair', 'Accident', 'Custom')",
            name="check_service_type"
        ),
        CheckConstraint(
            "status IN ('Pending', 'In Progress', 'Completed', 'Cancelled')",
            name="check_status"
        ),
    )
    
    # Relationship: Each booking belongs to one vehicle
    vehicle = relationship("Vehicle", back_populates="service_bookings")

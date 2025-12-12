from pydantic import BaseModel, Field
from datetime import date
from typing import Optional
from decimal import Decimal
from enum import Enum

# Enum for service types (matching the model)
class ServiceType(str, Enum):
    ROUTINE = "Routine"
    REPAIR = "Repair"
    ACCIDENT = "Accident"
    CUSTOM = "Custom"

# Enum for booking status (matching the model)
class BookingStatus(str, Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"
    CANCELLED = "Cancelled"

# Base schema with common fields
class BookingBase(BaseModel):
    vehicle_id: int = Field(..., description="ID of the vehicle being serviced")
    service_type: ServiceType = Field(..., description="Type of service")
    booking_date: date = Field(..., description="Date the booking was made")
    scheduled_date: date = Field(..., description="Date the service is scheduled")
    estimated_cost: Optional[Decimal] = Field(None, ge=0, description="Estimated cost of service")
    customer_notes: Optional[str] = Field(None, max_length=500, description="Customer notes about the service")

# Schema for creating a new booking
class BookingCreate(BookingBase):
    pass

# Schema for updating a booking
class BookingUpdate(BaseModel):
    vehicle_id: Optional[int] = None
    service_type: Optional[ServiceType] = None
    booking_date: Optional[date] = None
    scheduled_date: Optional[date] = None
    status: Optional[BookingStatus] = None
    estimated_cost: Optional[Decimal] = Field(None, ge=0)
    actual_cost: Optional[Decimal] = Field(None, ge=0)
    mechanic_notes: Optional[str] = Field(None, max_length=500)
    customer_notes: Optional[str] = Field(None, max_length=500)

# Schema for updating only the status
class BookingStatusUpdate(BaseModel):
    status: BookingStatus = Field(..., description="New status for the booking")

# Schema for returning booking data
class BookingResponse(BookingBase):
    id: int
    status: BookingStatus
    actual_cost: Optional[Decimal]
    mechanic_notes: Optional[str]

    class Config:
        from_attributes = True

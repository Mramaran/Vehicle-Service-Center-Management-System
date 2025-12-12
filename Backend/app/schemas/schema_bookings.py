# ServiceBooking Schemas - defines how booking data should look
# We use these to validate data coming in and going out of our API

from pydantic import BaseModel, field_validator, model_validator
from datetime import date
from typing import Optional
from decimal import Decimal
from enum import Enum

# Enum for service types
class ServiceType(str, Enum):
    ROUTINE = "Routine"
    REPAIR = "Repair"
    ACCIDENT = "Accident"
    CUSTOM = "Custom"

# Enum for booking status
class BookingStatus(str, Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"
    CANCELLED = "Cancelled"

# Schema for creating a new booking
class BookingCreate(BaseModel):
    vehicle_id: int
    service_type: ServiceType  # Must be: Routine, Repair, Accident, or Custom
    booking_date: date
    scheduled_date: date
    status: Optional[BookingStatus] = BookingStatus.PENDING
    estimated_cost: Optional[Decimal] = None
    actual_cost: Optional[Decimal] = None
    mechanic_notes: Optional[str] = None
    customer_notes: Optional[str] = None
    
    @field_validator('mechanic_notes', 'customer_notes')
    @classmethod
    def validate_notes(cls, v):
        if v is not None:
            if v and not v.strip():
                return None  # Convert whitespace-only to None
            if len(v) > 1000:
                raise ValueError('Notes must not exceed 1000 characters')
            return v.strip() if v else None
        return v
    
    @field_validator('booking_date')
    @classmethod
    def validate_booking_date(cls, v):
        # Booking date cannot be too far in the past (more than 1 year)
        from datetime import timedelta
        one_year_ago = date.today() - timedelta(days=365)
        if v < one_year_ago:
            raise ValueError('Booking date cannot be more than 1 year in the past')
        return v
    
    @field_validator('scheduled_date')
    @classmethod
    def validate_scheduled_date(cls, v):
        # Scheduled date should not be too far in the past
        if v < date.today():
            raise ValueError('Scheduled date cannot be in the past')
        return v
    
    @field_validator('vehicle_id')
    @classmethod
    def validate_vehicle_id(cls, v):
        if v <= 0:
            raise ValueError('Vehicle ID must be a positive integer')
        return v
    
    @field_validator('estimated_cost', 'actual_cost')
    @classmethod
    def validate_cost(cls, v):
        if v is not None:
            if v < 0:
                raise ValueError('Cost cannot be negative')
            # Ensure maximum 2 decimal places
            if v.as_tuple().exponent < -2:
                raise ValueError('Cost can have maximum 2 decimal places')
        return v
    
    @model_validator(mode='after')
    def validate_dates(self):
        if self.scheduled_date < self.booking_date:
            raise ValueError('Scheduled date cannot be before booking date')
        return self

# Schema for updating a booking
class BookingUpdate(BaseModel):
    service_type: Optional[ServiceType] = None
    scheduled_date: Optional[date] = None
    status: Optional[BookingStatus] = None
    estimated_cost: Optional[Decimal] = None
    actual_cost: Optional[Decimal] = None
    mechanic_notes: Optional[str] = None
    customer_notes: Optional[str] = None
    
    @field_validator('mechanic_notes', 'customer_notes')
    @classmethod
    def validate_notes(cls, v):
        if v is not None:
            if v and not v.strip():
                return None  # Convert whitespace-only to None
            if len(v) > 1000:
                raise ValueError('Notes must not exceed 1000 characters')
            return v.strip() if v else None
        return v
    
    @field_validator('scheduled_date')
    @classmethod
    def validate_scheduled_date(cls, v):
        if v is not None:
            # Scheduled date should not be in the past when updating
            if v < date.today():
                raise ValueError('Scheduled date cannot be in the past')
        return v
    
    @field_validator('estimated_cost', 'actual_cost')
    @classmethod
    def validate_cost(cls, v):
        if v is not None:
            if v < 0:
                raise ValueError('Cost cannot be negative')
            # Ensure maximum 2 decimal places
            if v.as_tuple().exponent < -2:
                raise ValueError('Cost can have maximum 2 decimal places')
        return v

# Schema for updating just the status
class BookingStatusUpdate(BaseModel):
    status: BookingStatus  # Must be: Pending, In Progress, Completed, or Cancelled

# Schema for returning booking data
class BookingResponse(BaseModel):
    id: int
    vehicle_id: int
    service_type: str
    booking_date: date
    scheduled_date: date
    status: str
    estimated_cost: Optional[Decimal]
    actual_cost: Optional[Decimal]
    mechanic_notes: Optional[str]
    customer_notes: Optional[str]
    
    class Config:
        from_attributes = True  # Allows converting from database model to Pydantic model

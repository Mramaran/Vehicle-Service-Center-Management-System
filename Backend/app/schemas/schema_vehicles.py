# Vehicle Schemas - defines how vehicle data should look
# We use these to validate data coming in and going out of our API

from pydantic import BaseModel, field_validator
from datetime import date
from typing import Optional

# Schema for creating a new vehicle
class VehicleCreate(BaseModel):
    customer_id: int
    make: str
    model: str
    year: int
    license_plate: str
    mileage: Optional[int] = None
    last_service_date: Optional[date] = None
    
    @field_validator('customer_id')
    @classmethod
    def validate_customer_id(cls, v):
        if v <= 0:
            raise ValueError('Customer ID must be a positive integer')
        return v
    
    @field_validator('year')
    @classmethod
    def validate_year(cls, v):
        current_year = date.today().year
        if v < 1886:  # First automobile invented
            raise ValueError('Year cannot be before 1886')
        if v > current_year + 1:  # Allow next year for new models
            raise ValueError(f'Year cannot be more than {current_year + 1}')
        return v
    
    @field_validator('mileage')
    @classmethod
    def validate_mileage(cls, v):
        if v is not None:
            if v < 0:
                raise ValueError('Mileage cannot be negative')
            if v > 1000000:  # Reasonable maximum
                raise ValueError('Mileage seems unreasonably high (max: 1,000,000)')
        return v

# Schema for updating a vehicle
class VehicleUpdate(BaseModel):
    make: Optional[str] = None
    model: Optional[str] = None
    year: Optional[int] = None
    license_plate: Optional[str] = None
    mileage: Optional[int] = None
    last_service_date: Optional[date] = None
    
    @field_validator('year')
    @classmethod
    def validate_year(cls, v):
        if v is not None:
            current_year = date.today().year
            if v < 1886:  # First automobile invented
                raise ValueError('Year cannot be before 1886')
            if v > current_year + 1:  # Allow next year for new models
                raise ValueError(f'Year cannot be more than {current_year + 1}')
        return v
    
    @field_validator('mileage')
    @classmethod
    def validate_mileage(cls, v):
        if v is not None:
            if v < 0:
                raise ValueError('Mileage cannot be negative')
            if v > 1000000:  # Reasonable maximum
                raise ValueError('Mileage seems unreasonably high (max: 1,000,000)')
        return v

# Schema for returning vehicle data
class VehicleResponse(BaseModel):
    id: int
    customer_id: int
    make: str
    model: str
    year: int
    license_plate: str
    mileage: Optional[int]
    last_service_date: Optional[date]
    
    class Config:
        from_attributes = True  # Allows converting from database model to Pydantic model

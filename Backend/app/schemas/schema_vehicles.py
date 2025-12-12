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
    
    @field_validator('make')
    @classmethod
    def validate_make(cls, v):
        if not v or not v.strip():
            raise ValueError('Make cannot be empty')
        v = v.strip()
        if len(v) < 2:
            raise ValueError('Make must be at least 2 characters long')
        if len(v) > 50:
            raise ValueError('Make must not exceed 50 characters')
        return v
    
    @field_validator('model')
    @classmethod
    def validate_model(cls, v):
        if not v or not v.strip():
            raise ValueError('Model cannot be empty')
        v = v.strip()
        if len(v) < 1:
            raise ValueError('Model must be at least 1 character long')
        if len(v) > 50:
            raise ValueError('Model must not exceed 50 characters')
        return v
    
    @field_validator('license_plate')
    @classmethod
    def validate_license_plate(cls, v):
        if not v or not v.strip():
            raise ValueError('License plate cannot be empty')
        v = v.strip().upper()  # Normalize to uppercase
        if len(v) < 2:
            raise ValueError('License plate must be at least 2 characters long')
        if len(v) > 20:
            raise ValueError('License plate must not exceed 20 characters')
        # Allow alphanumeric and common special characters
        import re
        if not re.match(r'^[A-Z0-9\-\s]+$', v):
            raise ValueError('License plate can only contain letters, numbers, hyphens, and spaces')
        return v
    
    @field_validator('last_service_date')
    @classmethod
    def validate_last_service_date(cls, v):
        if v is not None:
            if v > date.today():
                raise ValueError('Last service date cannot be in the future')
        return v
    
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
    
    @field_validator('make')
    @classmethod
    def validate_make(cls, v):
        if v is not None:
            if not v or not v.strip():
                raise ValueError('Make cannot be empty')
            v = v.strip()
            if len(v) < 2:
                raise ValueError('Make must be at least 2 characters long')
            if len(v) > 50:
                raise ValueError('Make must not exceed 50 characters')
            return v
        return v
    
    @field_validator('model')
    @classmethod
    def validate_model(cls, v):
        if v is not None:
            if not v or not v.strip():
                raise ValueError('Model cannot be empty')
            v = v.strip()
            if len(v) < 1:
                raise ValueError('Model must be at least 1 character long')
            if len(v) > 50:
                raise ValueError('Model must not exceed 50 characters')
            return v
        return v
    
    @field_validator('license_plate')
    @classmethod
    def validate_license_plate(cls, v):
        if v is not None:
            if not v or not v.strip():
                raise ValueError('License plate cannot be empty')
            v = v.strip().upper()  # Normalize to uppercase
            if len(v) < 2:
                raise ValueError('License plate must be at least 2 characters long')
            if len(v) > 20:
                raise ValueError('License plate must not exceed 20 characters')
            # Allow alphanumeric and common special characters
            import re
            if not re.match(r'^[A-Z0-9\-\s]+$', v):
                raise ValueError('License plate can only contain letters, numbers, hyphens, and spaces')
            return v
        return v
    
    @field_validator('last_service_date')
    @classmethod
    def validate_last_service_date(cls, v):
        if v is not None:
            if v > date.today():
                raise ValueError('Last service date cannot be in the future')
        return v
    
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

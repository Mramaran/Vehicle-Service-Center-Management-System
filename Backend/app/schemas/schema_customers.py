# Customer Schemas - defines how customer data should look
# We use these to validate data coming in and going out of our API

from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime
from typing import Optional
import re

# Schema for creating a new customer
class CustomerCreate(BaseModel):
    name: str
    email: EmailStr  # Validates that it's a proper email format
    phone: str
    address: Optional[str] = None
    
    @field_validator('phone')
    @classmethod
    def validate_phone(cls, v):
        # Remove any non-digit characters
        digits_only = re.sub(r'\D', '', v)
        if len(digits_only) != 10:
            raise ValueError('Phone number must be exactly 10 digits')
        if not digits_only.isdigit():
            raise ValueError('Phone number must contain only digits')
        return digits_only

# Schema for updating a customer
class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    
    @field_validator('phone')
    @classmethod
    def validate_phone(cls, v):
        if v is None:
            return v
        # Remove any non-digit characters
        digits_only = re.sub(r'\D', '', v)
        if len(digits_only) != 10:
            raise ValueError('Phone number must be exactly 10 digits')
        if not digits_only.isdigit():
            raise ValueError('Phone number must contain only digits')
        return digits_only

# Schema for returning customer data
class CustomerResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    address: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True  # Allows converting from database model to Pydantic model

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
    
    @field_validator('name')
    @classmethod
    def validate_name(cls, v):
        if not v or not v.strip():
            raise ValueError('Name cannot be empty')
        # Check if name contains only alphabets and spaces
        if not re.match(r'^[A-Za-z\s]+$', v):
            raise ValueError('Name must contain only alphabets and spaces')
        if len(v.strip()) < 2:
            raise ValueError('Name must be at least 2 characters long')
        if len(v.strip()) > 100:
            raise ValueError('Name must not exceed 100 characters')
        return v.strip()
    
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
    
    @field_validator('address')
    @classmethod
    def validate_address(cls, v):
        if v is not None:
            # Convert empty string to None
            if not v or not v.strip():
                if v == '':
                    return None
                raise ValueError('Address cannot be only whitespace')
            v = v.strip()
            if len(v) < 5:
                raise ValueError('Address must be at least 5 characters long')
            if len(v) > 200:
                raise ValueError('Address must not exceed 200 characters')
            return v
        return None

# Schema for updating a customer
class CustomerUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    
    @field_validator('name')
    @classmethod
    def validate_name(cls, v):
        if v is None:
            return v
        if not v or not v.strip():
            raise ValueError('Name cannot be empty')
        # Check if name contains only alphabets and spaces
        if not re.match(r'^[A-Za-z\s]+$', v):
            raise ValueError('Name must contain only alphabets and spaces')
        if len(v.strip()) < 2:
            raise ValueError('Name must be at least 2 characters long')
        if len(v.strip()) > 100:
            raise ValueError('Name must not exceed 100 characters')
        return v.strip()
    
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
    
    @field_validator('address')
    @classmethod
    def validate_address(cls, v):
        if v is not None:
            # Convert empty string to None
            if not v or not v.strip():
                if v == '':
                    return None
                raise ValueError('Address cannot be only whitespace')
            v = v.strip()
            if len(v) < 5:
                raise ValueError('Address must be at least 5 characters long')
            if len(v) > 200:
                raise ValueError('Address must not exceed 200 characters')
            return v
        return None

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

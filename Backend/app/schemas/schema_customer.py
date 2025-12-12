from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

# Base schema with common fields
class CustomerBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=100, description="Customer name")
    email: EmailStr = Field(..., description="Customer email address")
    phone: str = Field(..., min_length=10, max_length=15, description="Customer phone number")
    address: Optional[str] = Field(None, max_length=200, description="Customer address")

# Schema for creating a new customer
class CustomerCreate(CustomerBase):
    pass

# Schema for updating a customer
class CustomerUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, min_length=10, max_length=15)
    address: Optional[str] = Field(None, max_length=200)

# Schema for returning customer data
class CustomerResponse(CustomerBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

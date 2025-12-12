from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

# Base schema with common fields
class VehicleBase(BaseModel):
    customer_id: int = Field(..., description="ID of the customer who owns this vehicle")
    make: str = Field(..., min_length=2, max_length=50, description="Vehicle make (e.g., Toyota)")
    model: str = Field(..., min_length=2, max_length=50, description="Vehicle model (e.g., Camry)")
    year: int = Field(..., ge=1900, le=2100, description="Vehicle year")
    license_plate: str = Field(..., min_length=2, max_length=20, description="Vehicle license plate number")
    mileage: Optional[int] = Field(None, ge=0, description="Current mileage")
    last_service_date: Optional[date] = Field(None, description="Date of last service")

# Schema for creating a new vehicle
class VehicleCreate(VehicleBase):
    pass

# Schema for updating a vehicle
class VehicleUpdate(BaseModel):
    customer_id: Optional[int] = None
    make: Optional[str] = Field(None, min_length=2, max_length=50)
    model: Optional[str] = Field(None, min_length=2, max_length=50)
    year: Optional[int] = Field(None, ge=1900, le=2100)
    license_plate: Optional[str] = Field(None, min_length=2, max_length=20)
    mileage: Optional[int] = Field(None, ge=0)
    last_service_date: Optional[date] = None

# Schema for returning vehicle data
class VehicleResponse(VehicleBase):
    id: int

    class Config:
        from_attributes = True

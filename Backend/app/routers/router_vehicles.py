# Vehicle API Routes
# These are the endpoints that users will call to interact with vehicles

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database.database import get_db
from app.schemas.schema_vehicles import VehicleCreate, VehicleUpdate, VehicleResponse
from app.crud import crud_vehicles

# Create a router for vehicle endpoints
router = APIRouter(prefix="/vehicles", tags=["Vehicles"])

# POST /vehicles - Add a new vehicle
@router.post("/", response_model=VehicleResponse, status_code=201)
def create_vehicle(vehicle: VehicleCreate, db: Session = Depends(get_db)):
    # Check if license plate already exists
    existing_vehicle = crud_vehicles.get_vehicle_by_license_plate(db, vehicle.license_plate)
    if existing_vehicle:
        raise HTTPException(status_code=400, detail="License plate already registered")
    return crud_vehicles.create_vehicle(db, vehicle)

# GET /vehicles - Get all vehicles
@router.get("/", response_model=List[VehicleResponse])
def get_vehicles(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * limit
    vehicles = crud_vehicles.get_vehicles(db, skip=skip, limit=limit)
    return vehicles

# GET /vehicles/{id} - Get a specific vehicle
@router.get("/{vehicle_id}", response_model=VehicleResponse)
def get_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    vehicle = crud_vehicles.get_vehicle_by_id(db, vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle

# GET /vehicles/customer/{customer_id} - Get vehicles by customer
@router.get("/customer/{customer_id}", response_model=List[VehicleResponse])
def get_customer_vehicles(customer_id: int, db: Session = Depends(get_db)):
    vehicles = crud_vehicles.get_vehicles_by_customer(db, customer_id)
    return vehicles

# PUT /vehicles/{id} - Update a vehicle
@router.put("/{vehicle_id}", response_model=VehicleResponse)
def update_vehicle(
    vehicle_id: int,
    vehicle_update: VehicleUpdate,
    db: Session = Depends(get_db)
):
    vehicle = crud_vehicles.update_vehicle(db, vehicle_id, vehicle_update)
    if not vehicle:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return vehicle

# DELETE /vehicles/{id} - Delete a vehicle
@router.delete("/{vehicle_id}")
def delete_vehicle(vehicle_id: int, db: Session = Depends(get_db)):
    success = crud_vehicles.delete_vehicle(db, vehicle_id)
    if not success:
        raise HTTPException(status_code=404, detail="Vehicle not found")
    return {"message": "Vehicle deleted successfully"}

# GET /vehicles/filter - Filter vehicles
@router.get("/filter", response_model=List[VehicleResponse])
def filter_vehicles(
    make: Optional[str] = Query(None),
    model: Optional[str] = Query(None),
    year: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    vehicles = crud_vehicles.filter_vehicles(db, make=make, model=model, year=year)
    return vehicles

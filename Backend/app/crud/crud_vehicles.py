# CRUD operations for Vehicles
# These functions handle all database operations for vehicles

from sqlalchemy.orm import Session
from app.models.model_vehicles import Vehicle
from app.schemas.schema_vehicles import VehicleCreate, VehicleUpdate
from typing import List, Optional

# Create a new vehicle
def create_vehicle(db: Session, vehicle: VehicleCreate):
    new_vehicle = Vehicle(
        customer_id=vehicle.customer_id,
        make=vehicle.make,
        model=vehicle.model,
        year=vehicle.year,
        license_plate=vehicle.license_plate,
        mileage=vehicle.mileage,
        last_service_date=vehicle.last_service_date
    )
    db.add(new_vehicle)
    db.commit()
    db.refresh(new_vehicle)
    return new_vehicle

# Get all vehicles
def get_vehicles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Vehicle).offset(skip).limit(limit).all()

# Get a single vehicle by ID
def get_vehicle_by_id(db: Session, vehicle_id: int):
    return db.query(Vehicle).filter(Vehicle.id == vehicle_id).first()

# Get vehicles by customer ID
def get_vehicles_by_customer(db: Session, customer_id: int):
    return db.query(Vehicle).filter(Vehicle.customer_id == customer_id).all()

# Get vehicle by license plate
def get_vehicle_by_license_plate(db: Session, license_plate: str):
    return db.query(Vehicle).filter(Vehicle.license_plate == license_plate).first()

# Update a vehicle
def update_vehicle(db: Session, vehicle_id: int, vehicle_update: VehicleUpdate):
    vehicle = get_vehicle_by_id(db, vehicle_id)
    if not vehicle:
        return None
    
    # Update only the fields that were provided
    if vehicle_update.make is not None:
        vehicle.make = vehicle_update.make
    if vehicle_update.model is not None:
        vehicle.model = vehicle_update.model
    if vehicle_update.year is not None:
        vehicle.year = vehicle_update.year
    if vehicle_update.license_plate is not None:
        vehicle.license_plate = vehicle_update.license_plate
    if vehicle_update.mileage is not None:
        vehicle.mileage = vehicle_update.mileage
    if vehicle_update.last_service_date is not None:
        vehicle.last_service_date = vehicle_update.last_service_date
    
    db.commit()
    db.refresh(vehicle)
    return vehicle

# Delete a vehicle
def delete_vehicle(db: Session, vehicle_id: int):
    vehicle = get_vehicle_by_id(db, vehicle_id)
    if vehicle:
        db.delete(vehicle)
        db.commit()
        return True
    return False

# Filter vehicles by make, model, or year
def filter_vehicles(db: Session, make: Optional[str] = None, model: Optional[str] = None, year: Optional[int] = None):
    query = db.query(Vehicle)
    
    if make:
        # Escape special LIKE characters to prevent SQL injection
        escaped_make = make.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_')
        query = query.filter(Vehicle.make.like(f"%{escaped_make}%", escape='\\'))
    if model:
        # Escape special LIKE characters to prevent SQL injection
        escaped_model = model.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_')
        query = query.filter(Vehicle.model.like(f"%{escaped_model}%", escape='\\'))
    if year:
        query = query.filter(Vehicle.year == year)
    
    return query.all()

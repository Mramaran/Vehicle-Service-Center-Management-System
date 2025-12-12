# Booking API Routes
# These are the endpoints that users will call to interact with bookings

from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import date
from app.database.database import get_db
from app.schemas.schema_bookings import BookingCreate, BookingUpdate, BookingStatusUpdate, BookingResponse, BookingStatus
from app.crud import crud_bookings, crud_vehicles

# Create a router for booking endpoints
router = APIRouter(prefix="/bookings", tags=["Bookings"])

# POST /bookings - Create a new booking
@router.post("/", response_model=BookingResponse, status_code=201)
def create_booking(booking: BookingCreate, db: Session = Depends(get_db)):
    # Validate vehicle exists
    vehicle = crud_vehicles.get_vehicle_by_id(db, booking.vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail=f"Vehicle with ID {booking.vehicle_id} not found")
    
    return crud_bookings.create_booking(db, booking)

# GET /bookings - Get all bookings
@router.get("/", response_model=List[BookingResponse])
def get_bookings(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * limit
    bookings = crud_bookings.get_bookings(db, skip=skip, limit=limit)
    return bookings

# GET /bookings/status/{status} - Get bookings by status
@router.get("/status/{status}", response_model=List[BookingResponse])
def get_bookings_by_status(status: BookingStatus, db: Session = Depends(get_db)):
    bookings = crud_bookings.get_bookings_by_status(db, status.value)
    return bookings

# GET /bookings/date/{date} - Get bookings for a specific date
@router.get("/date/{booking_date}", response_model=List[BookingResponse])
def get_bookings_by_date(booking_date: date, db: Session = Depends(get_db)):
    bookings = crud_bookings.get_bookings_by_date(db, booking_date)
    return bookings

# GET /bookings/upcoming - Get upcoming bookings
@router.get("/upcoming", response_model=List[BookingResponse])
def get_upcoming_bookings(db: Session = Depends(get_db)):
    bookings = crud_bookings.get_upcoming_bookings(db)
    return bookings

# GET /bookings/search - Search bookings
@router.get("/search", response_model=List[BookingResponse])
def search_bookings(
    vehicle_id: Optional[int] = Query(None, gt=0),
    db: Session = Depends(get_db)
):
    bookings = crud_bookings.search_bookings(db, vehicle_id=vehicle_id)
    return bookings

# GET /bookings/{id} - Get a specific booking
@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking(booking_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    booking = crud_bookings.get_booking_by_id(db, booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

# PUT /bookings/{id} - Update a booking
@router.put("/{booking_id}", response_model=BookingResponse)
def update_booking(
    booking_id: int = Path(..., gt=0),
    booking_update: BookingUpdate = None,
    db: Session = Depends(get_db)
):
    # Get existing booking to validate dates
    existing_booking = crud_bookings.get_booking_by_id(db, booking_id)
    if not existing_booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    
    # If scheduled_date is being updated, validate it against booking_date
    if booking_update.scheduled_date is not None:
        if booking_update.scheduled_date < existing_booking.booking_date:
            raise HTTPException(
                status_code=400, 
                detail="Scheduled date cannot be before booking date"
            )
    
    booking = crud_bookings.update_booking(db, booking_id, booking_update)
    return booking

# PUT /bookings/{id}/status - Update booking status
@router.put("/{booking_id}/status", response_model=BookingResponse)
def update_booking_status(
    booking_id: int = Path(..., gt=0),
    status_update: BookingStatusUpdate = None,
    db: Session = Depends(get_db)
):
    booking = crud_bookings.update_booking_status(db, booking_id, status_update)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

# DELETE /bookings/{id} - Delete a booking
@router.delete("/{booking_id}")
def delete_booking(booking_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    success = crud_bookings.delete_booking(db, booking_id)
    if not success:
        raise HTTPException(status_code=404, detail="Booking not found")
    return {"message": "Booking deleted successfully"}

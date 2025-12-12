# CRUD operations for Service Bookings
# These functions handle all database operations for bookings

from sqlalchemy.orm import Session
from app.models.model_bookings import ServiceBooking
from app.schemas.schema_bookings import BookingCreate, BookingUpdate, BookingStatusUpdate
from typing import List, Optional
from datetime import date, timedelta

# Create a new booking
def create_booking(db: Session, booking: BookingCreate):
    new_booking = ServiceBooking(
        vehicle_id=booking.vehicle_id,
        service_type=booking.service_type,
        booking_date=booking.booking_date,
        scheduled_date=booking.scheduled_date,
        status=booking.status,
        estimated_cost=booking.estimated_cost,
        actual_cost=booking.actual_cost,
        mechanic_notes=booking.mechanic_notes,
        customer_notes=booking.customer_notes
    )
    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)
    return new_booking

# Get all bookings
def get_bookings(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ServiceBooking).offset(skip).limit(limit).all()

# Get a single booking by ID
def get_booking_by_id(db: Session, booking_id: int):
    return db.query(ServiceBooking).filter(ServiceBooking.id == booking_id).first()

# Get bookings by status
def get_bookings_by_status(db: Session, status: str):
    return db.query(ServiceBooking).filter(ServiceBooking.status == status).all()

# Get bookings for a specific date
def get_bookings_by_date(db: Session, booking_date: date):
    return db.query(ServiceBooking).filter(ServiceBooking.scheduled_date == booking_date).all()

# Get upcoming bookings (next 7 days)
def get_upcoming_bookings(db: Session):
    today = date.today()
    next_week = today + timedelta(days=7)
    return db.query(ServiceBooking).filter(
        ServiceBooking.scheduled_date >= today,
        ServiceBooking.scheduled_date <= next_week
    ).all()

# Update a booking
def update_booking(db: Session, booking_id: int, booking_update: BookingUpdate):
    booking = get_booking_by_id(db, booking_id)
    if not booking:
        return None
    
    # Update only the fields that were provided
    if booking_update.service_type is not None:
        booking.service_type = booking_update.service_type
    if booking_update.scheduled_date is not None:
        booking.scheduled_date = booking_update.scheduled_date
    if booking_update.status is not None:
        booking.status = booking_update.status
    if booking_update.estimated_cost is not None:
        booking.estimated_cost = booking_update.estimated_cost
    if booking_update.actual_cost is not None:
        booking.actual_cost = booking_update.actual_cost
    if booking_update.mechanic_notes is not None:
        booking.mechanic_notes = booking_update.mechanic_notes
    if booking_update.customer_notes is not None:
        booking.customer_notes = booking_update.customer_notes
    
    db.commit()
    db.refresh(booking)
    return booking

# Update booking status only
def update_booking_status(db: Session, booking_id: int, status_update: BookingStatusUpdate):
    booking = get_booking_by_id(db, booking_id)
    if not booking:
        return None
    
    booking.status = status_update.status
    db.commit()
    db.refresh(booking)
    return booking

# Delete a booking
def delete_booking(db: Session, booking_id: int):
    booking = get_booking_by_id(db, booking_id)
    if booking:
        db.delete(booking)
        db.commit()
        return True
    return False

# Search bookings by vehicle or customer (through vehicle)
def search_bookings(db: Session, vehicle_id: Optional[int] = None):
    query = db.query(ServiceBooking)
    
    if vehicle_id:
        query = query.filter(ServiceBooking.vehicle_id == vehicle_id)
    
    return query.all()

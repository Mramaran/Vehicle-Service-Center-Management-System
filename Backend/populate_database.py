"""
Script to truncate and populate database with sample data
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta
import random

from app.database.database import Base
from app.models.model_customers import Customer
from app.models.model_vehicles import Vehicle
from app.models.model_bookings import ServiceBooking
from app.configuration.config import settings

# Create engine and session
engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def truncate_tables():
    """Drop all tables and recreate them"""
    print("Truncating all tables...")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    print("✓ All tables truncated and recreated")

def populate_customers(db):
    """Add 15 customer records"""
    print("\nAdding 15 customers...")
    customers = [
        Customer(name="John Smith", email="john.smith@email.com", phone="5551234567", address="123 Main St, New York, NY 10001"),
        Customer(name="Sarah Johnson", email="sarah.j@email.com", phone="5551234568", address="456 Oak Ave, Los Angeles, CA 90001"),
        Customer(name="Michael Brown", email="mbrown@email.com", phone="5551234569", address="789 Pine Rd, Chicago, IL 60601"),
        Customer(name="Emily Davis", email="emily.davis@email.com", phone="5551234570", address="321 Elm St, Houston, TX 77001"),
        Customer(name="Robert Wilson", email="rwilson@email.com", phone="5551234571", address="654 Maple Dr, Phoenix, AZ 85001"),
        Customer(name="Jennifer Martinez", email="jmartinez@email.com", phone="5551234572", address="987 Cedar Ln, Philadelphia, PA 19101"),
        Customer(name="David Anderson", email="danderson@email.com", phone="5551234573", address="147 Birch St, San Antonio, TX 78201"),
        Customer(name="Lisa Taylor", email="ltaylor@email.com", phone="5551234574", address="258 Walnut Ave, San Diego, CA 92101"),
        Customer(name="James Thomas", email="jthomas@email.com", phone="5551234575", address="369 Spruce Rd, Dallas, TX 75201"),
        Customer(name="Mary Jackson", email="mjackson@email.com", phone="5551234576", address="741 Ash St, San Jose, CA 95101"),
        Customer(name="Christopher White", email="cwhite@email.com", phone="5551234577", address="852 Willow Dr, Austin, TX 78701"),
        Customer(name="Patricia Harris", email="pharris@email.com", phone="5551234578", address="963 Poplar Ln, Jacksonville, FL 32099"),
        Customer(name="Daniel Clark", email="dclark@email.com", phone="5551234579", address="159 Cherry St, Fort Worth, TX 76101"),
        Customer(name="Linda Lewis", email="llewis@email.com", phone="5551234580", address="357 Hickory Ave, Columbus, OH 43085"),
        Customer(name="Matthew Robinson", email="mrobinson@email.com", phone="5551234581", address="486 Sycamore Rd, Charlotte, NC 28201"),
    ]
    
    db.add_all(customers)
    db.commit()
    print(f"✓ Added {len(customers)} customers")
    return customers

def populate_vehicles(db, customers):
    """Add 15 vehicle records"""
    print("\nAdding 15 vehicles...")
    
    makes_models = [
        ("Toyota", "Camry", 2020),
        ("Honda", "Accord", 2019),
        ("Ford", "F-150", 2021),
        ("Chevrolet", "Silverado", 2020),
        ("Tesla", "Model 3", 2022),
        ("BMW", "X5", 2021),
        ("Mercedes", "C-Class", 2020),
        ("Audi", "Q5", 2021),
        ("Nissan", "Altima", 2019),
        ("Hyundai", "Sonata", 2020),
        ("Mazda", "CX-5", 2021),
        ("Subaru", "Outback", 2020),
        ("Volkswagen", "Tiguan", 2021),
        ("Jeep", "Grand Cherokee", 2022),
        ("Ram", "1500", 2021),
    ]
    
    vehicles = []
    for i, (make, model, year) in enumerate(makes_models):
        customer = customers[i]
        vehicle = Vehicle(
            customer_id=customer.id,
            make=make,
            model=model,
            year=year,
            license_plate=f"ABC{1000+i}",
            mileage=random.randint(5000, 80000),
            last_service_date=(datetime.now() - timedelta(days=random.randint(30, 365))).date()
        )
        vehicles.append(vehicle)
    
    db.add_all(vehicles)
    db.commit()
    print(f"✓ Added {len(vehicles)} vehicles")
    return vehicles

def populate_bookings(db, vehicles):
    """Add 15 booking records"""
    print("\nAdding 15 bookings...")
    
    service_types = ["Routine", "Repair", "Accident", "Custom"]
    statuses = ["Pending", "In Progress", "Completed", "Cancelled"]
    
    bookings = []
    for i, vehicle in enumerate(vehicles):
        booking_date = datetime.now() - timedelta(days=random.randint(1, 60))
        scheduled_date = booking_date + timedelta(days=random.randint(1, 14))
        
        status = random.choice(statuses)
        actual_cost = None
        
        if status == "Completed":
            actual_cost = round(random.uniform(100, 1500), 2)
        
        booking = ServiceBooking(
            vehicle_id=vehicle.id,
            service_type=random.choice(service_types),
            booking_date=booking_date.date(),
            scheduled_date=scheduled_date.date(),
            status=status,
            estimated_cost=round(random.uniform(100, 1500), 2),
            actual_cost=actual_cost,
            mechanic_notes=f"Service booking for {vehicle.make} {vehicle.model}",
            customer_notes=f"Customer notes for vehicle {vehicle.license_plate}"
        )
        bookings.append(booking)
    
    db.add_all(bookings)
    db.commit()
    print(f"✓ Added {len(bookings)} bookings")
    return bookings

def main():
    """Main function to populate database"""
    print("=" * 60)
    print("DATABASE POPULATION SCRIPT")
    print("=" * 60)
    
    # Truncate tables
    truncate_tables()
    
    # Create session
    db = SessionLocal()
    
    try:
        # Populate tables
        customers = populate_customers(db)
        vehicles = populate_vehicles(db, customers)
        bookings = populate_bookings(db, vehicles)
        
        print("\n" + "=" * 60)
        print("DATABASE POPULATED SUCCESSFULLY!")
        print("=" * 60)
        print(f"Total Customers: {len(customers)}")
        print(f"Total Vehicles: {len(vehicles)}")
        print(f"Total Bookings: {len(bookings)}")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    main()

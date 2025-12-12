# CRUD operations for Customers
# These functions handle all database operations for customers

from sqlalchemy.orm import Session
from app.models.model_customers import Customer
from app.schemas.schema_customers import CustomerCreate, CustomerUpdate
from typing import List, Optional

# Create a new customer
def create_customer(db: Session, customer: CustomerCreate):
    # Create a new customer object with the data provided
    new_customer = Customer(
        name=customer.name,
        email=customer.email,
        phone=customer.phone,
        address=customer.address
    )
    db.add(new_customer)  # Add to database
    db.commit()  # Save changes
    db.refresh(new_customer)  # Get the updated data (with ID)
    return new_customer

# Get all customers with pagination
def get_customers(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Customer).offset(skip).limit(limit).all()

# Get a single customer by ID
def get_customer_by_id(db: Session, customer_id: int):
    return db.query(Customer).filter(Customer.id == customer_id).first()

# Get customer by email
def get_customer_by_email(db: Session, email: str):
    return db.query(Customer).filter(Customer.email == email).first()

# Get customer by phone
def get_customer_by_phone(db: Session, phone: str):
    return db.query(Customer).filter(Customer.phone == phone).first()

# Update a customer
def update_customer(db: Session, customer_id: int, customer_update: CustomerUpdate):
    customer = get_customer_by_id(db, customer_id)
    if not customer:
        return None
    
    # Update only the fields that were provided
    if customer_update.name is not None:
        customer.name = customer_update.name
    if customer_update.email is not None:
        customer.email = customer_update.email
    if customer_update.phone is not None:
        customer.phone = customer_update.phone
    if customer_update.address is not None:
        customer.address = customer_update.address
    
    db.commit()
    db.refresh(customer)
    return customer

# Delete a customer
def delete_customer(db: Session, customer_id: int):
    customer = get_customer_by_id(db, customer_id)
    if customer:
        db.delete(customer)
        db.commit()
        return True
    return False

# Search customers by name, email, or phone
def search_customers(db: Session, search_term: str):
    # Escape special LIKE characters to prevent SQL injection
    escaped_term = search_term.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_')
    search_pattern = f"%{escaped_term}%"
    return db.query(Customer).filter(
        (Customer.name.like(search_pattern, escape='\\')) |
        (Customer.email.like(search_pattern, escape='\\')) |
        (Customer.phone.like(search_pattern, escape='\\'))
    ).all()

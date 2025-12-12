# Customer API Routes
# These are the endpoints that users will call to interact with customers

from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database.database import get_db
from app.schemas.schema_customers import CustomerCreate, CustomerUpdate, CustomerResponse
from app.crud import crud_customers

# Create a router for customer endpoints
router = APIRouter(prefix="/customers", tags=["Customers"])

# POST /customers - Create a new customer
@router.post("/", response_model=CustomerResponse, status_code=201)
def create_customer(customer: CustomerCreate, db: Session = Depends(get_db)):
    # Check if email already exists
    existing_customer = crud_customers.get_customer_by_email(db, customer.email)
    if existing_customer:
        raise HTTPException(status_code=409, detail="Email already registered")
    # Check if phone already exists
    existing_phone = crud_customers.get_customer_by_phone(db, customer.phone)
    if existing_phone:
        raise HTTPException(status_code=409, detail="Phone number already registered")
    return crud_customers.create_customer(db, customer)

# GET /customers - Get all customers (with pagination)
@router.get("/", response_model=List[CustomerResponse])
def get_customers(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    skip = (page - 1) * limit
    customers = crud_customers.get_customers(db, skip=skip, limit=limit)
    return customers

# GET /customers/search - Search customers
@router.get("/search", response_model=List[CustomerResponse])
def search_customers(search: str = Query(..., min_length=2, description="Search term (minimum 2 characters)"), db: Session = Depends(get_db)):
    customers = crud_customers.search_customers(db, search)
    return customers

# GET /customers/{id} - Get a specific customer
@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(customer_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    customer = crud_customers.get_customer_by_id(db, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

# PUT /customers/{id} - Update a customer
@router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(
    customer_id: int = Path(..., gt=0),
    customer_update: CustomerUpdate = None,
    db: Session = Depends(get_db)
):
    # Check if customer exists
    existing_customer = crud_customers.get_customer_by_id(db, customer_id)
    if not existing_customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    
    # Check if email is being updated and if it's already taken by another customer
    if customer_update.email is not None:
        email_exists = crud_customers.get_customer_by_email(db, customer_update.email)
        if email_exists and email_exists.id != customer_id:
            raise HTTPException(status_code=409, detail="Email already registered")
    
    # Check if phone is being updated and if it's already taken by another customer
    if customer_update.phone is not None:
        phone_exists = crud_customers.get_customer_by_phone(db, customer_update.phone)
        if phone_exists and phone_exists.id != customer_id:
            raise HTTPException(status_code=409, detail="Phone number already registered")
    
    customer = crud_customers.update_customer(db, customer_id, customer_update)
    return customer

# DELETE /customers/{id} - Delete a customer
@router.delete("/{customer_id}")
def delete_customer(customer_id: int = Path(..., gt=0), db: Session = Depends(get_db)):
    success = crud_customers.delete_customer(db, customer_id)
    if not success:
        raise HTTPException(status_code=404, detail="Customer not found")
    return {"message": "Customer deleted successfully"}

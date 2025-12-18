# Vehicle Service Center Management System - Backend

## 📋 Project Overview
This is a FastAPI backend for managing a vehicle service center. It allows you to:
- Manage customers (add, view, update, delete)
- Manage vehicles (track cars, their details, and owners)
- Manage service bookings (schedule services, track status)

## 🏗️ Project Structure
```
Backend/
├── app/
│   ├── configuration/      # Database and app settings
│   ├── crud/              # Database operations (Create, Read, Update, Delete)
│   ├── database/          # Database connection setup
│   ├── models/            # Database table definitions
│   ├── routers/           # API endpoint definitions
│   ├── schemas/           # Data validation models
│   └── main.py           # Main application file
├── requirements.txt      # Required Python packages
└── README.md            # This file!
```

## 🚀 Getting Started

### Step 1: Install Python
Make sure you have Python 3.8 or higher installed on your computer.

### Step 2: Create a Virtual Environment
```bash
# Navigate to the Backend folder

cd "D:\AI Lab\Vehicle\Backend"

# Create a virtual environment
python -m venv .venv

# Activate it (Windows)
.venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate
```

### Step 3: Install Required Packages
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
# Make sure you're in the Backend folder
uvicorn app.main:app --reload
```

### Step 5: Test the API
Open your web browser and go to:
- **API Documentation**: http://127.0.0.1:8000/docs
- **Alternative Docs**: http://127.0.0.1:8000/redoc
- **Test Endpoint**: http://127.0.0.1:8000/

## 📚 API Endpoints

### Customers
- `POST /customers` - Create a new customer
- `GET /customers` - Get all customers (with pagination)
- `GET /customers/{id}` - Get a specific customer
- `PUT /customers/{id}` - Update a customer
- `DELETE /customers/{id}` - Delete a customer
- `GET /customers/search?search=term` - Search customers

### Vehicles
- `POST /vehicles` - Add a new vehicle
- `GET /vehicles` - Get all vehicles
- `GET /vehicles/{id}` - Get a specific vehicle
- `GET /vehicles/customer/{customer_id}` - Get all vehicles for a customer
- `PUT /vehicles/{id}` - Update a vehicle
- `DELETE /vehicles/{id}` - Delete a vehicle
- `GET /vehicles/filter?make=Toyota&year=2020` - Filter vehicles

### Service Bookings
- `POST /bookings` - Create a new booking
- `GET /bookings` - Get all bookings
- `GET /bookings/{id}` - Get a specific booking
- `GET /bookings/status/{status}` - Get bookings by status
- `GET /bookings/date/{date}` - Get bookings for a date
- `GET /bookings/upcoming` - Get upcoming bookings (next 7 days)
- `PUT /bookings/{id}` - Update a booking
- `PUT /bookings/{id}/status` - Update only the status
- `DELETE /bookings/{id}` - Delete a booking
- `GET /bookings/search?vehicle_id=1` - Search bookings

## 💡 Understanding the Code

### What is FastAPI?
FastAPI is a modern Python framework for building APIs. It's fast, easy to learn, and provides automatic documentation.

### What is SQLAlchemy?
SQLAlchemy is a tool that lets us work with databases using Python code instead of writing SQL queries.

### What is Pydantic?
Pydantic validates data - it makes sure the data coming into our API is correct before we save it to the database.

### Project Flow
1. **User makes a request** (e.g., "Create a new customer")
2. **Router receives it** (router_customers.py)
3. **Schema validates the data** (schema_customers.py)
4. **CRUD function processes it** (crud_customers.py)
5. **Model saves to database** (model_customers.py)
6. **Response sent back to user**

## 🔧 Common Issues & Solutions

### Issue: "Module not found"
**Solution**: Make sure you installed all requirements: `pip install -r requirements.txt`

### Issue: "Port already in use"
**Solution**: Either stop the other program using port 8000, or run on a different port:
```bash
uvicorn app.main:app --reload --port 8001
```

### Issue: Database locked
**Solution**: Make sure you don't have the database file open in another program.

## 📝 Database Schema

### Customers Table
- id (Primary Key)
- name
- email (Unique)
- phone
- address
- created_at

### Vehicles Table
- id (Primary Key)
- customer_id (Foreign Key → Customers)
- make
- model
- year
- license_plate (Unique)
- mileage
- last_service_date

### Service Bookings Table
- id (Primary Key)
- vehicle_id (Foreign Key → Vehicles)
- service_type (Routine, Repair, Accident, Custom)
- booking_date
- scheduled_date
- status (Pending, In Progress, Completed, Cancelled)
- estimated_cost
- actual_cost
- mechanic_notes
- customer_notes

## 🎓 Learning Resources
- FastAPI Documentation: https://fastapi.tiangolo.com/
- SQLAlchemy Tutorial: https://docs.sqlalchemy.org/en/14/tutorial/
- Python Official Docs: https://docs.python.org/3/

## 🤝 Need Help?
If you're stuck, remember:
1. Check the error message carefully
2. Look at the line number where the error occurred
3. Make sure all required packages are installed
4. Verify your database path in config.py is correct

Happy Coding! 🚀

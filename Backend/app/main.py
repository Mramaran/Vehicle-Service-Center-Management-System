# Main application file - This is where everything starts!
# This file creates the FastAPI app and connects all the routes

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.database import engine, Base
from app.routers import router_customers, router_vehicles, router_bookings

# Create all database tables
# This reads our models and creates the actual tables in the database
Base.metadata.create_all(bind=engine)

# Create the FastAPI application
app = FastAPI(
    title="Vehicle Service Center API",
    description="API for managing vehicle service center operations",
    version="1.0.0"
)

# Add CORS middleware to allow frontend to connect
# CORS = Cross-Origin Resource Sharing - lets browsers access our API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, PUT, DELETE)
    allow_headers=["*"],  # Allows all headers
)

# Include all our routers (this connects our endpoints to the app)
app.include_router(router_customers.router)
app.include_router(router_vehicles.router)
app.include_router(router_bookings.router)

# Root endpoint - just to test if the API is running
@app.get("/")
def read_root():
    return {
        "message": "Welcome to Vehicle Service Center API!",
        "docs": "/docs",  # Go here to see all available endpoints
        "version": "1.0.0"
    }

# Health check endpoint - to check if API is working
@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "API is running successfully!"}

# To run this application, use the command:
# uvicorn app.main:app --reload
# Then visit: http://127.0.0.1:8000/docs to see the interactive API documentation

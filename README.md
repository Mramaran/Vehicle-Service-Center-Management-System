# Vehicle Service Center Management System

A full-stack web application for managing vehicle service center operations, including customer management, vehicle tracking, and service booking scheduling.

## 📋 Overview

This system enables vehicle service centers to efficiently manage:
- **Customer Information** - Registration, contact details, and service history
- **Vehicle Database** - Track vehicles with make, model, year, and service records
- **Service Bookings** - Schedule and manage service appointments with status tracking

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight database
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **Next.js 16** - React framework
- **React 19** - UI library
- **Tailwind CSS 4** - Utility-first CSS framework
- **Axios** - HTTP client

## 🏗️ Project Structure

```
Vehicle/
├── Backend/
│   ├── app/
│   │   ├── configuration/      # App and database settings
│   │   ├── crud/              # Database CRUD operations
│   │   ├── database/          # Database connection and session
│   │   ├── models/            # SQLAlchemy database models
│   │   ├── routers/           # API route handlers
│   │   ├── schemas/           # Pydantic validation schemas
│   │   └── main.py           # FastAPI application entry point
│   ├── populate_database.py  # Database seeding script
│   ├── requirements.txt      # Python dependencies
│   └── test_api.html        # API testing interface
├── Frontend/
│   └── vehicle-service/
│       ├── src/
│       │   ├── app/          # Next.js pages and routes
│       │   ├── components/   # Reusable React components
│       │   ├── context/      # React Context API
│       │   ├── lib/          # Utility functions and API config
│       │   └── services/     # API service layer
│       ├── package.json
│       └── next.config.mjs
└── DataBase/                 # SQLite database storage
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Node.js 18 or higher
- npm or yarn

### Backend Setup

1. **Navigate to Backend directory**
   ```bash
   cd Backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate virtual environment**
   - Windows: `.venv\Scripts\activate`
   - Mac/Linux: `source .venv/bin/activate`

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the server**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Access API Documentation**
   - Swagger UI: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc

### Frontend Setup

1. **Navigate to Frontend directory**
   ```bash
   cd Frontend/vehicle-service
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Run development server**
   ```bash
   npm run dev
   ```

4. **Open application**
   - Browser: http://localhost:3000

## 📡 API Endpoints

### Customer Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/customers` | Create new customer |
| GET | `/customers` | Get all customers (with pagination) |
| GET | `/customers/{id}` | Get customer by ID |
| PUT | `/customers/{id}` | Update customer |
| DELETE | `/customers/{id}` | Delete customer |
| GET | `/customers/search?search=term` | Search customers |

### Vehicle Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/vehicles` | Add new vehicle |
| GET | `/vehicles` | Get all vehicles |
| GET | `/vehicles/{id}` | Get vehicle by ID |
| GET | `/vehicles/customer/{customer_id}` | Get vehicles by customer |
| PUT | `/vehicles/{id}` | Update vehicle |
| DELETE | `/vehicles/{id}` | Delete vehicle |
| GET | `/vehicles/filter?make=Toyota&year=2020` | Filter vehicles |

### Service Booking Management
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/bookings` | Create new booking |
| GET | `/bookings` | Get all bookings |
| GET | `/bookings/{id}` | Get booking by ID |
| GET | `/bookings/status/{status}` | Get bookings by status |
| GET | `/bookings/date/{date}` | Get bookings for specific date |
| GET | `/bookings/upcoming` | Get upcoming bookings (next 7 days) |
| PUT | `/bookings/{id}` | Update booking |
| PUT | `/bookings/{id}/status` | Update booking status only |
| DELETE | `/bookings/{id}` | Delete booking |
| GET | `/bookings/search?vehicle_id=1` | Search bookings |

## 🎨 Frontend Features

### Pages

- **Dashboard** (`/dashboard`) - Overview with statistics and upcoming bookings
- **Customer Management**
  - Customer List (`/customers/list`) - View and manage all customers
  - Add Customer (`/customers/add`) - Register new customers
  - Customer Details (`/customers/[id]`) - View customer details and vehicles
- **Vehicle Management**
  - Vehicle List (`/vehicles/list`) - View and manage all vehicles
  - Add Vehicle (`/vehicles/add`) - Register new vehicles
- **Service Bookings**
  - Booking Calendar (`/bookings/calendar`) - View bookings by date
  - Create Booking (`/bookings/create`) - Schedule new service appointments
  - Booking List (`/bookings/list`) - Manage all bookings
- **Reports** (`/reports`) - Advanced search and filtering

### UI Components

- Responsive design with Tailwind CSS
- Loading states for async operations
- Error handling with custom error pages (404, 500)
- Form validation
- Reusable components (Button, Card, Input, Table, Modal, etc.)
- Context API for state management

## 💾 Database Schema

### Customers Table
```sql
id, name, email, phone, address, created_at
```

### Vehicles Table
```sql
id, customer_id, make, model, year, license_plate, mileage, last_service_date
```

### Service Bookings Table
```sql
id, vehicle_id, service_type, booking_date, scheduled_date, status, 
estimated_cost, actual_cost, mechanic_notes, customer_notes
```

**Service Types:** Routine, Repair, Accident, Custom  
**Booking Status:** Pending, In Progress, Completed, Cancelled

## 🔧 Development

### Backend Development
- Uses FastAPI for automatic API documentation
- SQLAlchemy ORM for database operations
- Pydantic schemas for data validation
- Proper exception handling and HTTP status codes
- CORS enabled for frontend integration

### Frontend Development
```bash
npm run dev      # Start development server
npm run build    # Build for production
npm start        # Start production server
npm run lint     # Run ESLint
```

## 📝 Query Parameters

### Pagination
```
?page=1&limit=10
```

### Filtering
```
?make=Toyota&year=2020
?status=Completed&from_date=2024-01-01
```

### Search
```
?search=johndoe@email.com
```

## 🧪 Testing

- **Backend API Testing**: Use the test interface at `Backend/test_api.html` or Swagger UI at http://127.0.0.1:8000/docs
- **Database Population**: Run `populate_database.py` to seed the database with sample data

## 📚 Documentation

- [Backend README](Backend/README.md) - Detailed backend documentation
- [Backend Quick Start](Backend/QUICKSTART.md) - Beginner-friendly setup guide
- [Case Study](Casestudy.txt) - Complete project specifications

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is created for educational purposes.

## 👨‍💻 Author

Developed as part of a full-stack development case study.

## 🙏 Acknowledgments

- FastAPI framework for excellent API development experience
- Next.js team for the powerful React framework
- Tailwind CSS for utility-first styling

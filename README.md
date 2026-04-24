#Car Rental System

## Overview

This project is a full-stack Car Rental System built using FastAPI (backend), React (frontend), and SQLite (database).
It allows users to view available cars, rent them for a time period, and cancel rentals.

The system enforces non-overlapping bookings, ensures availability constraints, and provides a dashboard with analytics charts.

---

## Tech Stack

* Backend: FastAPI, SQLAlchemy, SQLite
* Frontend:ReactJS, Axios
* Charts: Chart.js
* Testing: Pytest
* SDK: OpenAPI Generator (Python SDK)
* Database Migration: Alembic (or SQLAlchemy schema creation)]

---

## Features

#Backend

* Add new cars
* View available cars
* Rent cars with date validation
* Prevent overlapping rentals
* Cancel rentals
* Proper error handling

#Frontend

* View cars in a filterable table (model, year, price)
* Rent a car
* Cancel a rental
* Dynamic UI updates

### Dashboard 

* Rentals per "Make" (aggregated chart)
* Top 3 most rented models
* Real-time-like updates (polling)

---

## Business Logic

* A car can only be rented if available
* Overlapping rentals are not allowed
* Cancelling a rental frees the car
* If all cars are booked → new rental is rejected

---

## Database Schema

### Cars Table

* id (Primary Key)
* make
* model
* year
* daily_rate
* available

### Rentals Table

* id (Primary Key)
* car_id (Foreign Key)
* user_name
* start_date
* end_date

---

##  Setup Instructions

Step 1: Run setup script

```bash
setupdev.bat
```

This will:

* Create virtual environment
* Install backend dependencies
* Run migrations
* Install frontend dependencies

---
Step 2: Run application

```bash
runapplication.bat
```

This will:

* Start backend (FastAPI)
* Start frontend (React)

---

# Access Application

* Frontend: http://localhost:3000
* Backend API Docs: http://127.0.0.1:8000/docs

---

# Running Tests

```bash
cd backend
pytest
```

---

# SDK Usage

SDK generated using OpenAPI Generator:

```bash
openapi-generator-cli generate -i http://localhost:8000/openapi.json -g python -o car_rental_sdk
```

### Example:

```python
from openapi_client import ApiClient
from openapi_client.api.cars_api import CarsApi

client = ApiClient()
api = CarsApi(client)

cars = api.get_cars_cars_get()
print(cars)
```

---

#Sample Data

Use:

```bash
seed_data.sql
```

to populate initial test data.

---

#Project Structure

```
car_rental_system/
│
├── backend/
	├── unit_tests/
	├── seed_data.sql
├── frontend/
├── car_rental_sdk/
├── requirements.txt
├── setupdev.bat
├── runapplication.bat
├── README.md
```

---

## Notes

* The frontend communicates only via API (no direct DB access)
* Charts are implemented as a bonus feature
* System is designed to be modular and extensible

---

# Author

[Sucheta P]

---

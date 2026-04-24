from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app import models 
import pytest

TEST_DB_URL = "sqlite:///./test.db"

engine = create_engine(TEST_DB_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(bind=engine)

# Create tables
Base.metadata.create_all(bind=engine)


@pytest.fixture
def db_session():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

from app import crud, schemas
from app.services import rental_service
from datetime import datetime    

#TEST 1 — Create Car
def test_create_car(db_session):
    car = crud.create_car(db_session, schemas.CarCreate(
        make="Toyota",
        model="Camry",
        year=2022,
        daily_rate=100
    ))

    assert car.id is not None   #Check if this condition is TRUE — otherwise fail the test
    assert car.make == "Toyota"

#TEST 2 — Successful Rental    
def test_rent_car_success(db_session):
    car = crud.create_car(db_session, schemas.CarCreate(
        make="Honda",
        model="Civic",
        year=2021,
        daily_rate=90
    ))

    rental = rental_service.rent_car(
        db_session,
        car.id,
        schemas.RentalCreate(
            user_name="Test",
            start_date=datetime(2026, 4, 25),
            end_date=datetime(2026, 4, 28)
        )
    )

    assert rental.car_id == car.id

#TEST 3 — Overlapping Rental
def test_rent_car_overlap(db_session):
    car = crud.create_car(db_session, schemas.CarCreate(
        make="Hyundai",
        model="i20",
        year=2023,
        daily_rate=80
    ))

    # First booking
    rental_service.rent_car(
        db_session,
        car.id,
        schemas.RentalCreate(
            user_name="User1",
            start_date=datetime(2026, 4, 25),
            end_date=datetime(2026, 4, 28)
        )
    )

    # Overlapping booking
    with pytest.raises(Exception):
        rental_service.rent_car(
            db_session,
            car.id,
            schemas.RentalCreate(
                user_name="User2",
                start_date=datetime(2026, 4, 26),
                end_date=datetime(2026, 4, 29)
            )
        )    

#TEST 4 — Cancel Rental
def test_cancel_rental(db_session):
    car = crud.create_car(db_session, schemas.CarCreate(
        make="Kia",
        model="Seltos",
        year=2022,
        daily_rate=110
    ))

    rental = rental_service.rent_car(
        db_session,
        car.id,
        schemas.RentalCreate(
            user_name="Test",
            start_date=datetime(2026, 4, 25),
            end_date=datetime(2026, 4, 28)
        )
    )

    response = rental_service.cancel_rental(db_session, rental.id)

    assert response["message"] == "Rental cancelled successfully"        
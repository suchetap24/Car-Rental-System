from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, crud
from ..database import get_db
from ..services import rental_service,car_service

router = APIRouter(prefix="/cars", tags=["Cars"])


# Add a new car
@router.post("/", response_model=schemas.CarResponse)
def create_car(car: schemas.CarCreate, db: Session = Depends(get_db)):
    return crud.create_car(db, car)


# Get all cars
@router.get("/", response_model=list[schemas.CarResponse])
def get_cars(db: Session = Depends(get_db)):
    return crud.get_cars(db)


# Get car by ID
@router.get("/{car_id}", response_model=schemas.CarResponse)
def get_car(car_id: int, db: Session = Depends(get_db)):
    return crud.get_car(db, car_id)

#delete car
@router.delete("/{car_id}")
def delete_car(car_id: int, db: Session = Depends(get_db)):
    return car_service.delete_car(db, car_id)
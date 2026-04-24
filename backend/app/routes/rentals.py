from fastapi import APIRouter, Depends
from ..database import get_db
from ..services import rental_service
from sqlalchemy.orm import Session
from .. import schemas,models
from typing import List

router = APIRouter(prefix="/rentals", tags=["Rentals"])

#Rent a car
@router.post("/{car_id}/rent", response_model=schemas.RentalResponse)
def rent_car(car_id: int, rental: schemas.RentalCreate, db: Session = Depends(get_db)):
    return rental_service.rent_car(db, car_id, rental)

#Cancel rental
@router.delete("/{rental_id}")
def cancel_rental(rental_id: int, db: Session = Depends(get_db)):
    return rental_service.cancel_rental(db, rental_id)

@router.get("/", response_model=List[schemas.RentalResponse])
def get_rentals(db: Session = Depends(get_db)):
    return db.query(models.Rental).all()
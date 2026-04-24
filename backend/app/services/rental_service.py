from sqlalchemy.orm import Session
from fastapi import HTTPException
from .. import crud, schemas
from sqlalchemy.orm import Session

def rent_car(db: Session, car_id: int, rental: schemas.RentalCreate):
    
    # 1. Check if car exists
    car = crud.get_car(db, car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")

    # 2. Check overlapping rentals
    overlaps = crud.get_overlapping_rentals(
        db,
        car_id,
        rental.start_date,
        rental.end_date
    )

    if overlaps:
        raise HTTPException(
            status_code=409,
            detail="Car already booked for these dates"
        )

    # 3. Create rental
    new_rental = crud.create_rental(db, car_id, rental)

    return new_rental

def cancel_rental(db: Session, rental_id: int):

    rental = crud.delete_rental(db, rental_id)

    if not rental:
        raise HTTPException(status_code=404, detail="Rental not found")

    return {"message": "Rental cancelled successfully"}
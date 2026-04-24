from fastapi import HTTPException
from .. import crud

def delete_car(db, car_id: int):
    car = crud.delete_car(db, car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    return {"message": "Car deleted successfully"}
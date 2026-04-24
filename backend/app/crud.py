from sqlalchemy.orm import Session
from . import models, schemas

#Create a car
def create_car(db: Session, car: schemas.CarCreate):
    db_car = models.Car(**car.model_dump())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car
#Get all cars
def get_cars(db: Session):
    return db.query(models.Car).all()

#Get car by ID
def get_car(db: Session, car_id: int):
    return db.query(models.Car).filter(models.Car.id == car_id).first()

#Create rental
def create_rental(db: Session, car_id: int, rental: schemas.RentalCreate):
    db_rental = models.Rental(
        car_id=car_id,
        user_name=rental.user_name,
        start_date=rental.start_date,
        end_date=rental.end_date
    )
    db.add(db_rental)
    db.commit()
    db.refresh(db_rental)
    return db_rental

#Prevent overlapping rentals
def get_overlapping_rentals(db: Session, car_id: int, start_date, end_date):
    return db.query(models.Rental).filter(
        models.Rental.car_id == car_id,
        models.Rental.start_date <= end_date,
        models.Rental.end_date >= start_date
    ).all()

#Delete rental
def delete_rental(db: Session, rental_id: int):
    rental = db.query(models.Rental).filter(models.Rental.id == rental_id).first()
    if rental:
        db.delete(rental)
        db.commit()
    return rental

#delete car
def delete_car(db, car_id: int):
    car = db.query(models.Car).filter(models.Car.id == car_id).first()
    if car:
        db.delete(car)
        db.commit()
    return car    
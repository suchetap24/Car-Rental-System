from pydantic import BaseModel
from datetime import datetime

# -------- CAR --------

class CarBase(BaseModel):
    make: str
    model: str
    year: int
    daily_rate: float


class CarCreate(CarBase):
    pass


class CarResponse(CarBase):
    id: int
    available: bool

    class Config:
        from_attributes = True


# -------- RENTAL --------

class RentalCreate(BaseModel):
    user_name: str
    start_date: datetime
    end_date: datetime


class RentalResponse(BaseModel):
    id: int
    car_id: int
    user_name: str
    start_date: datetime
    end_date: datetime
    rental_date: datetime

    class Config:
        from_attributes = True
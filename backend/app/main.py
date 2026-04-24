from fastapi import FastAPI
from .database import engine, Base
from . import models
from .routes import cars, rentals
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(cars.router)
app.include_router(rentals.router)

@app.get("/")
def read_root():
    return {"message": "Car Rental API running"}
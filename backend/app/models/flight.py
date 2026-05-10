from pydantic import BaseModel, Field
from typing import Optional

class FlightBase(BaseModel):
    flight_number: str = Field(..., description="Flight number")
    departure_airport: str = Field(..., description="Departure airport code")
    arrival_airport: str = Field(..., description="Arrival airport code")
    departure_time: str = Field(..., description="Scheduled departure time")
    arrival_time: str = Field(..., description="Scheduled arrival time")

class FlightCreate(FlightBase):
    pass

class FlightInDB(FlightBase):
    id: int

    class Config:
        orm_mode = True

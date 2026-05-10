from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models.flight import FlightCreate, FlightInDB
from ..services.flight_service import FlightService

router = APIRouter(prefix="/flights", tags=["flights"])

@router.post("/", response_model=FlightInDB, status_code=status.HTTP_201_CREATED)
async def create_flight(flight: FlightCreate, db: Session = Depends(get_db)):
    service = FlightService(db)
    return await service.create_flight(flight)

@router.get("/", response_model=List[FlightInDB])
async def list_flights(db: Session = Depends(get_db)):
    service = FlightService(db)
    return await service.list_flights()

@router.get("/{flight_number}", response_model=FlightInDB)
async def get_flight(flight_number: str, db: Session = Depends(get_db)):
    service = FlightService(db)
    flight = await service.get_flight(flight_number)
    if not flight:
        raise HTTPException(status_code=404, detail="Flight not found")
    return flight

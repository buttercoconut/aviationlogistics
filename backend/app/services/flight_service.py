from sqlalchemy.orm import Session
from ..models import Flight
from ..models.flight import FlightCreate

class FlightService:
    def __init__(self, db: Session):
        self.db = db

    async def create_flight(self, flight: FlightCreate):
        db_flight = Flight(**flight.dict())
        self.db.add(db_flight)
        self.db.commit()
        self.db.refresh(db_flight)
        return db_flight

    async def list_flights(self):
        return self.db.query(Flight).all()

    async def get_flight(self, flight_number: str):
        return self.db.query(Flight).filter(Flight.flight_number == flight_number).first()

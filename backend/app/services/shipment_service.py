from sqlalchemy.orm import Session
from ..models import Shipment
from ..models.shipment import ShipmentCreate, ShipmentUpdate

class ShipmentService:
    def __init__(self, db: Session):
        self.db = db

    async def create_shipment(self, shipment: ShipmentCreate):
        db_shipment = Shipment(**shipment.dict())
        self.db.add(db_shipment)
        self.db.commit()
        self.db.refresh(db_shipment)
        return db_shipment

    async def list_shipments(self):
        return self.db.query(Shipment).all()

    async def get_shipment(self, shipment_id: str):
        return self.db.query(Shipment).filter(Shipment.shipment_id == shipment_id).first()

    async def update_shipment(self, shipment_id: str, shipment: ShipmentUpdate):
        db_shipment = await self.get_shipment(shipment_id)
        if not db_shipment:
            return None
        for key, value in shipment.dict(exclude_unset=True).items():
            setattr(db_shipment, key, value)
        self.db.commit()
        self.db.refresh(db_shipment)
        return db_shipment

    async def update_status(self, shipment_id: str, status_update: ShipmentUpdate):
        return await self.update_shipment(shipment_id, status_update)

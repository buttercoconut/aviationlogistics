"""Service layer for shipment operations.

Encapsulates database access and Kafka publishing.
"""

from sqlalchemy.orm import Session
from ..models.shipment import Shipment, ShipmentStatus
from ..kafka import send_status_update

class ShipmentService:
    def __init__(self, db: Session):
        self.db = db

    def get_shipment(self, shipment_id: int) -> Shipment:
        return self.db.query(Shipment).filter(Shipment.id == shipment_id).first()

    def update_status(self, shipment_id: int, new_status: ShipmentStatus) -> Shipment:
        shipment = self.get_shipment(shipment_id)
        if not shipment:
            return None
        shipment.status = new_status
        self.db.commit()
        self.db.refresh(shipment)
        # Publish to Kafka
        send_status_update(shipment.id, shipment.status.value, shipment.tracking_number)
        return shipment

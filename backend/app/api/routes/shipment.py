"""API router for shipment endpoints.

Only the status‑update endpoint is implemented for brevity.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from ...db import SessionLocal
from ...services.shipment_service import ShipmentService
from ...models.shipment import ShipmentStatus

router = APIRouter()

class StatusUpdateRequest(BaseModel):
    status: ShipmentStatus

# Dependency to get DB session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.patch("/{shipment_id}", response_model=dict, status_code=status.HTTP_200_OK)
async def update_shipment_status(
    shipment_id: int,
    payload: StatusUpdateRequest,
    db: Session = Depends(get_db),
):
    service = ShipmentService(db)
    shipment = service.update_status(shipment_id, payload.status)
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return {
        "shipment_id": shipment.id,
        "tracking_number": shipment.tracking_number,
        "status": shipment.status.value,
        "last_updated": shipment.last_updated,
    }

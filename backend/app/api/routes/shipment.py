from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..models.shipment import ShipmentCreate, ShipmentUpdate, ShipmentInDB
from ..services.shipment_service import ShipmentService

router = APIRouter(prefix="/shipments", tags=["shipments"])

@router.post("/", response_model=ShipmentInDB, status_code=status.HTTP_201_CREATED)
async def create_shipment(shipment: ShipmentCreate, db: Session = Depends(get_db)):
    service = ShipmentService(db)
    return await service.create_shipment(shipment)

@router.get("/", response_model=List[ShipmentInDB])
async def list_shipments(db: Session = Depends(get_db)):
    service = ShipmentService(db)
    return await service.list_shipments()

@router.get("/{shipment_id}", response_model=ShipmentInDB)
async def get_shipment(shipment_id: str, db: Session = Depends(get_db)):
    service = ShipmentService(db)
    shipment = await service.get_shipment(shipment_id)
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipment

@router.put("/{shipment_id}", response_model=ShipmentInDB)
async def update_shipment(shipment_id: str, shipment: ShipmentUpdate, db: Session = Depends(get_db)):
    service = ShipmentService(db)
    updated = await service.update_shipment(shipment_id, shipment)
    if not updated:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return updated

@router.put("/{shipment_id}/status", response_model=ShipmentInDB)
async def update_status(shipment_id: str, status_update: ShipmentUpdate, db: Session = Depends(get_db)):
    service = ShipmentService(db)
    updated = await service.update_status(shipment_id, status_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return updated

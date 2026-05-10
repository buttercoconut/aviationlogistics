from pydantic import BaseModel, Field
from typing import Optional

class ShipmentBase(BaseModel):
    shipment_id: str = Field(..., description="Unique shipment identifier")
    origin: str = Field(..., description="Origin airport code")
    destination: str = Field(..., description="Destination airport code")
    status: str = Field(..., description="Current status of shipment")
    flight_number: Optional[str] = Field(None, description="Assigned flight number")
    eta: Optional[str] = Field(None, description="Estimated time of arrival")

class ShipmentCreate(ShipmentBase):
    pass

class ShipmentUpdate(BaseModel):
    status: Optional[str] = None
    flight_number: Optional[str] = None
    eta: Optional[str] = None

class ShipmentInDB(ShipmentBase):
    id: int

    class Config:
        orm_mode = True

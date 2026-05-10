from fastapi import FastAPI
from .api.routes import shipment, flight

app = FastAPI(title="Aviation Logistics API")

app.include_router(shipment.router)
app.include_router(flight.router)

@app.get("/health")
async def health_check():
    return {"status": "ok"}

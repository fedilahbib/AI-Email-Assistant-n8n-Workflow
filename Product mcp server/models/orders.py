from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# ORDER MODEL
class Order(BaseModel):
    id: str
    customer_name: str
    product_name: str
    quantity: int
    price_per_unit: float
    total_price: float
    status: str  # e.g., "booked", "shipped", "delivered"
    booking_date: datetime
    notes: Optional[str] = None
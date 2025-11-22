from pydantic import BaseModel
from typing import Optional
import json
import re
from typing import Dict, List, Optional

class AddOrderData(BaseModel):
    id: str
    threadId: str
    snippet: str
    payload: dict
    sizeEstimate: int
    historyId: str
    internalDate: str
    labels: List[Dict]
    From: str
    Subject: str
    To: str
    customer_name: str
    product_name: str
    quantity: int
    price_per_unit: float
    notes: Optional[str] = ""
    tool: str = "add_order"
    toolCallId: Optional[str] = None
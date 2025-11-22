from fastmcp import FastMCP
import uuid
from datetime import datetime
from models.orders import Order
from models.get_orders import GetOrderInput
from models.search_order_input import SearchOrderInput
from typing import Dict, List, Optional



app = FastMCP(name="order-mcp-server")

# In-memory DB for orders
ORDERS = []

@app.tool()
def add_order(
    id: str,
    threadId: str,
    snippet: str,
    payload: Dict,
    sizeEstimate: int,
    historyId: str,
    internalDate: str,
    labels: List[Dict],
    From: str,
    Subject: str,
    To: str,
    customer_name: str,
    product_name: str,
    quantity: int,
    price_per_unit: float,
    notes: Optional[str] = "",
    tool: str = "add_order",
    toolCallId: Optional[str] = None
):
    """Book a new order"""
    total_price = quantity * price_per_unit
    new_order = Order(
        id=str(uuid.uuid4()),
        customer_name=customer_name,
        product_name=product_name,
        quantity=quantity,
        price_per_unit=price_per_unit,
        total_price=total_price,
        status="booked", 
        booking_date=datetime.now(),
        notes=notes
    )
    ORDERS.append(new_order)
    return {"message": "Order booked", "order": new_order.dict()}

@app.tool()
def search_orders(data: SearchOrderInput):
    """Search orders by customer or product"""
    q = data.query.lower()
    results = [o.dict() for o in ORDERS if q in o.customer_name.lower() or q in o.product_name.lower()]
    return {"results": results}

@app.tool()
def get_order(data: GetOrderInput):
    """Get order details by ID"""
    for o in ORDERS:
        if o.id == data.order_id:
            return {"order": o.dict()}
    return {"error": "Order not found"}

# RUN SERVER
if __name__ == "__main__":
    app.run(transport="http", port=8000)

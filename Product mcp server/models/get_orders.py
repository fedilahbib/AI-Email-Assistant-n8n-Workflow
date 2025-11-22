
from pydantic import BaseModel


class GetOrderInput(BaseModel):
    order_id: str

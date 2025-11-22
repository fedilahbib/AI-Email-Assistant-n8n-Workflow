from pydantic import BaseModel

class SearchOrderInput(BaseModel):
    query: str  # can search by customer or product name
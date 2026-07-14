from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

# Create FastAPI instance
app = FastAPI()

# Define a Pydantic model for request validation
class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

@app.post("/items/")
async def create_item(item: Item):
    # Process the received data
    # You can access fields using item.name, item.price, etc.
    
    # Calculate total price if tax is provided
    if item.tax:
        total = item.price + item.tax
    else:
        total = item.price
    
    # Return a response
    return {
        "message": f"Item '{item.name}' created successfully",
        "item_data": item.dict(),  # Convert Pydantic model to dict
        "total_price": total,
        "status": "success"
    }

# Example JSON input for the POST request: 
# {
#     "name": "Gaming Mouse",
#     "description": "RGB wireless mouse",
#     "price": 59.99,
#     "tax": 5.00
# }

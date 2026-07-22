from pydantic import BaseModel
from typing import Optional

class Customer(BaseModel):
    id: Optional[int] = None   # Optional, defaults to None
    name: str
    email: str

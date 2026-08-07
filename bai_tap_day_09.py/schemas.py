from typing import Optional 
from pydantic import BaseModel

class BookBase(BaseModel):
    title: str
    author: str
    price: float
    quantity: int

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None

class BookResponse(BookCreate):
    id: int

    model_config = {
        "from_attributes": True
    }
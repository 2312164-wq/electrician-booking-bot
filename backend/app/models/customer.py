from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class CustomerCreate(BaseModel):
    name: str
    phone: str
    email: Optional[EmailStr] = None
    address: str


class Customer(CustomerCreate):
    created_at: datetime = datetime.utcnow()
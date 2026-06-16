from pydantic import BaseModel
from datetime import datetime


class BookingCreate(BaseModel):
    customer_name: str
    phone: str
    address: str

    service_type: str

    booking_date: str
    booking_time: str

    notes: str | None = None


class Booking(BookingCreate):
    booking_id: str

    status: str = "pending"

    created_at: datetime = datetime.utcnow()